#!/usr/bin/env python3
"""
AI Tutor — slice 1: speaking animated tutor companion.

Local-only web server:
  * Serves the companion page (index.html)
  * POST /api/chat  -> grounded answer from LM Studio + kb/ retrieval
  * POST /api/tts   -> Edge neural TTS audio (mp3) for the tutor's reply
  * GET  /api/search?q=... -> debug: which kb chunks a question retrieves
  * GET  /health    -> status JSON
  * Auto-starts LM Studio (the brain) in the background when it is down

Stdlib only. TTS shells out to the edge-tts CLI from the AI-Roundtable
project's venv (same voices Andrew approved there).
"""

import json
import re
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

# ============================== CONFIG ==============================
# Everything Andrew might want to change lives here.
PORT = 8470                                   # overridden by argv[1] if given
LM_BASE_URL = "http://127.0.0.1:1234/v1"      # LM Studio (OpenAI-compatible)
LM_MODEL = ""                                 # blank = auto-detect first chat model loaded in LM Studio
BRAIN_MODEL = "liquid/lfm2.5-1.2b"            # model auto-start loads if LM Studio is up with nothing loaded
LMS_CLI = Path.home() / ".lmstudio" / "bin" / "lms"   # LM Studio CLI (preferred auto-start route)
BRAIN_WAIT_SECONDS = 90                       # how long auto-start waits for the brain to come up
TTS_VOICE = "en-US-AvaNeural"                 # Edge neural voice (warm; same family as AI Roundtable)
# NOTE: the venv's edge-tts script has a broken shebang (its path contains a
# space), so TTS is invoked as a module through the venv's python instead.
EDGE_TTS_PYTHON = Path.home() / "Documents" / "AI Projects" / "AI-Roundtable" / "tts-venv" / "bin" / "python"
MAX_REPLY_TOKENS = 260                        # spoken answers stay short
TOP_CHUNKS = 3                                # kb chunks injected per question
HISTORY_TURNS = 6                             # prior turns sent for context
# ====================================================================

ROOT = Path(__file__).resolve().parent
KB_DIR = ROOT / "kb"
INDEX_HTML = ROOT / "index.html"

SYSTEM_PROMPT = (
    "You are a friendly, encouraging study tutor talking out loud with a student. "
    "Answer using the study material provided when it covers the question; explain "
    "clearly in plain spoken language. Keep every answer short: about 100 to 130 "
    "words maximum, just a few natural sentences, because your answer is read aloud. "
    "Use no markdown, no lists, no headings, no asterisks - only natural sentences. "
    "If the study material does not cover the question, say so plainly and briefly, "
    "then give at most a one-sentence general pointer. Stay on the student's question."
)

STOPWORDS = set(
    "what is the a an of to in on for and or do does did how why when where which who "
    "can could should would i you it its it's this that these those with without "
    "between difference different explain tell me about please is are was were be been "
    "give an example".split()
)


def log(msg):
    print(f"[AI Tutor {time.strftime('%H:%M:%S')}] {msg}", flush=True)


# ------------------------- knowledge base -------------------------

def split_sections(text):
    sections, heading, buf = [], "(intro)", []
    for line in text.splitlines():
        if re.match(r"^#{1,4}\s", line):
            if buf:
                sections.append((heading, "\n".join(buf)))
            heading = line.lstrip("#").strip()
            buf = []
        else:
            buf.append(line)
    if buf:
        sections.append((heading, "\n".join(buf)))
    return sections


def split_piece(body, max_chars=900):
    body = body.strip()
    if not body:
        return []
    if len(body) <= max_chars:
        return [body]
    out, cur = [], ""
    for para in re.split(r"\n\s*\n", body):
        if cur and len(cur) + len(para) + 2 > max_chars:
            out.append(cur)
            cur = para
        else:
            cur = (cur + "\n\n" + para) if cur else para
    if cur:
        out.append(cur)
    return out


def load_kb():
    chunks = []
    if not KB_DIR.is_dir():
        log(f"WARNING: kb folder missing at {KB_DIR}")
        return chunks
    for path in sorted(KB_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        for heading, body in split_sections(text):
            for piece in split_piece(body):
                chunks.append({"source": path.name, "heading": heading, "text": piece})
    log(f"Knowledge base loaded: {len(chunks)} chunks from "
        f"{len(set(c['source'] for c in chunks))} guide(s)")
    return chunks


KB_CHUNKS = load_kb()


def query_terms(question):
    words = re.findall(r"[a-z0-9']+", question.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 1]


def retrieve(question, top=TOP_CHUNKS):
    terms = query_terms(question)
    if not terms:
        return []
    scored = []
    for chunk in KB_CHUNKS:
        hay = (chunk["heading"] + " " + chunk["text"]).lower()
        head = chunk["heading"].lower()
        score = 0.0
        for term in terms:
            n = hay.count(term)
            if n:
                score += 1.0 + min(n, 5) * 0.25
            if term in head:
                score += 1.5
        if score > 0:
            scored.append((score, chunk))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [dict(chunk, score=round(score, 2)) for score, chunk in scored[:top]]


# --------------------------- LM Studio ----------------------------

def lm_models(timeout=10):
    req = urllib.request.Request(LM_BASE_URL.rstrip("/") + "/models")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return [m.get("id", "") for m in data.get("data", [])]


def resolve_model():
    if LM_MODEL:
        return LM_MODEL
    models = lm_models()
    chat_models = [m for m in models if m and "embed" not in m.lower()]
    return chat_models[0] if chat_models else (models[0] if models else "")

# --------------------- LM Studio auto-start ---------------------
# The tutor starts its own brain: if LM Studio is not serving, bring it
# up in the background (lms CLI if present, else the app bundle); if it
# is serving but empty, load BRAIN_MODEL. No-op when already ready.

_brain_lock = threading.Lock()
_brain = {"state": "unknown", "detail": ""}   # unknown | starting | ready | offline


def _set_brain(state, detail=""):
    _brain["state"] = state
    _brain["detail"] = detail


def brain_state():
    return dict(_brain)


def brain_probe():
    """Read-only check of the brain. Returns (state, model): 'ready'
    (a chat model is loaded), 'no_model' (API up, nothing loaded), or
    'down' (API not answering). Never changes anything."""
    try:
        models = lm_models(timeout=3)
    except Exception:
        return "down", ""
    chat = [m for m in models if m and "embed" not in m.lower()]
    if chat:
        return "ready", chat[0]
    return "no_model", ""


def _wait_for_brain(deadline):
    """Poll until the brain reports ready or the deadline passes."""
    while time.time() < deadline:
        state, model = brain_probe()
        if state == "ready":
            return model
        time.sleep(2)
    return ""


def ensure_brain(reason="startup"):
    """Make sure LM Studio is serving with a model loaded, starting it
    in the background if needed. Serialized: concurrent callers queue up
    and later ones find the brain already ready. Returns True if ready."""
    with _brain_lock:
        state, model = brain_probe()
        if state == "ready":
            _set_brain("ready", model)
            log(f"Brain check ({reason}): already up - {model}. Nothing to start.")
            return True

        _set_brain("starting", "warming up")
        deadline = time.time() + BRAIN_WAIT_SECONDS

        if state == "down":
            log(f"Brain check ({reason}): LM Studio is not serving - "
                "starting it in the background...")
            started = False
            if LMS_CLI.exists():
                try:
                    res = subprocess.run([str(LMS_CLI), "server", "start"],
                                         capture_output=True, text=True, timeout=45)
                    started = res.returncode == 0
                    log(f"  lms server start -> rc={res.returncode} "
                        f"{(res.stdout or res.stderr).strip()[:160]}")
                except Exception as exc:
                    log(f"  lms server start failed: {exc}")
            if not started:
                log("  Falling back to launching the LM Studio app in the background...")
                try:
                    subprocess.run(["open", "-g", "-a", "LM Studio"],
                                   capture_output=True, timeout=20)
                except Exception as exc:
                    log(f"  open LM Studio failed: {exc}")
            while time.time() < deadline and brain_probe()[0] == "down":
                time.sleep(2)
            state, model = brain_probe()
            if state == "ready":
                _set_brain("ready", model)
                log(f"Brain ready: {model}")
                return True
            if state == "down":
                _set_brain("offline", "LM Studio did not start in time")
                log(f"Brain still offline after {BRAIN_WAIT_SECONDS}s - "
                    "LM Studio may need attention.")
                return False

        # API is up but nothing is loaded: load the configured model.
        log(f"Brain check ({reason}): LM Studio is up but no model is loaded - "
            f"loading {BRAIN_MODEL}...")
        if LMS_CLI.exists():
            try:
                res = subprocess.run([str(LMS_CLI), "load", BRAIN_MODEL],
                                     capture_output=True, text=True, timeout=240)
                log(f"  lms load {BRAIN_MODEL} -> rc={res.returncode} "
                    f"{(res.stdout or res.stderr).strip()[:160]}")
            except Exception as exc:
                log(f"  lms load failed: {exc}")
        else:
            log("  lms CLI not found - cannot load a model automatically.")
        model = _wait_for_brain(max(deadline, time.time() + 30))
        if model:
            _set_brain("ready", model)
            log(f"Brain ready: {model}")
            return True
        _set_brain("offline", "model did not load in time")
        log("Brain not ready: the model did not load in time.")
        return False


def _brain_unreachable(exc):
    """True if a chat failure looks like 'brain down / empty' - worth one
    ensure_brain() + retry."""
    if isinstance(exc, urllib.error.URLError):
        reason = getattr(exc, "reason", None)
        if isinstance(reason, (ConnectionRefusedError, TimeoutError)):
            return True
        text = str(reason or exc)
        return ("Connection refused" in text or "Errno 61" in text
                or "Errno 111" in text)
    return isinstance(exc, RuntimeError) and "No model is loaded" in str(exc)


def chat_with_retry(question, history):
    """lm_chat with a single auto-start + retry when the brain is down."""
    try:
        return lm_chat(question, history)
    except Exception as exc:
        if not _brain_unreachable(exc):
            raise
        log(f"Brain call failed ({exc}) - auto-starting the brain, "
            "then retrying once...")
        if ensure_brain(reason="chat retry"):
            return lm_chat(question, history)
        raise


def lm_chat(question, history):
    model = resolve_model()
    if not model:
        raise RuntimeError("No model is loaded in LM Studio.")
    chunks = retrieve(question)
    if chunks:
        material = "\n\n".join(
            f"[{c['source']} — {c['heading']}]\n{c['text']}" for c in chunks
        )
    else:
        material = "(No matching study material was found for this question.)"
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for turn in (history or [])[-HISTORY_TURNS:]:
        role = turn.get("role")
        content = (turn.get("content") or "").strip()
        if role in ("user", "assistant") and content:
            messages.append({"role": role, "content": content[:1200]})
    messages.append({
        "role": "user",
        "content": f"Study material:\n{material}\n\nStudent question: {question}",
    })
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.6,
        "max_tokens": MAX_REPLY_TOKENS,
    }
    req = urllib.request.Request(
        LM_BASE_URL.rstrip("/") + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    reply = data["choices"][0]["message"]["content"].strip()
    sources = [{"source": c["source"], "heading": c["heading"]} for c in chunks]
    return reply, sources, model


# ------------------------------- TTS -------------------------------

def clean_for_speech(text):
    text = re.sub(r"[*#`>_]+", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def synthesize(text):
    if not EDGE_TTS_PYTHON.exists():
        raise RuntimeError(f"edge-tts venv python not found at {EDGE_TTS_PYTHON}")
    spoken = clean_for_speech(text)
    if not spoken:
        raise RuntimeError("Nothing to speak.")
    with tempfile.TemporaryDirectory() as tmp:
        txt = Path(tmp) / "reply.txt"
        mp3 = Path(tmp) / "reply.mp3"
        txt.write_text(spoken, encoding="utf-8")
        result = subprocess.run(
            [str(EDGE_TTS_PYTHON), "-m", "edge_tts", "--voice", TTS_VOICE,
             "--file", str(txt), "--write-media", str(mp3)],
            capture_output=True, text=True, timeout=90,
        )
        if result.returncode != 0 or not mp3.exists() or mp3.stat().st_size == 0:
            raise RuntimeError(f"edge-tts failed: {result.stderr.strip()[:300]}")
        return mp3.read_bytes()


# ------------------------------ server ------------------------------

class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):  # quiet default logging; we log our own
        pass

    def _send(self, code, body, content_type="application/json"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode("utf-8")
        elif isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._send(200, INDEX_HTML.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/health":
            info = {"status": "ok", "port": PORT, "tts_voice": TTS_VOICE,
                    "kb_chunks": len(KB_CHUNKS),
                    "kb_sources": sorted(set(c["source"] for c in KB_CHUNKS)),
                    "lm_base": LM_BASE_URL, "lm_reachable": False, "model": "",
                    "brain": _brain["state"], "brain_detail": _brain["detail"]}
            try:
                info["model"] = resolve_model()
                info["lm_reachable"] = bool(info["model"])
            except Exception as exc:
                info["lm_error"] = str(exc)[:200]
            self._send(200, info)
        elif self.path.startswith("/api/search"):
            from urllib.parse import urlparse, parse_qs
            q = parse_qs(urlparse(self.path).query).get("q", [""])[0]
            hits = retrieve(q, top=5)
            self._send(200, {"question": q, "hits": [
                {"source": h["source"], "heading": h["heading"],
                 "score": h["score"], "preview": h["text"][:220]} for h in hits]})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        try:
            if self.path == "/api/chat":
                body = self._read_json()
                question = (body.get("message") or "").strip()
                if not question:
                    return self._send(400, {"error": "empty message"})
                log(f"Q: {question[:120]}")
                started = time.time()
                reply, sources, model = chat_with_retry(question, body.get("history"))
                log(f"A ({model}, {time.time() - started:.1f}s, "
                    f"{len(sources)} source chunk(s)): {reply[:100]}")
                self._send(200, {"reply": reply, "sources": sources, "model": model})
            elif self.path == "/api/tts":
                body = self._read_json()
                text = (body.get("text") or "").strip()
                if not text:
                    return self._send(400, {"error": "empty text"})
                started = time.time()
                audio = synthesize(text)
                log(f"TTS ({TTS_VOICE}, {len(audio)} bytes, "
                    f"{time.time() - started:.1f}s): {text[:60]}")
                self._send(200, audio, "audio/mpeg")
            else:
                self._send(404, {"error": "not found"})
        except Exception as exc:
            log(f"ERROR on {self.path}: {exc}")
            self._send(502, {"error": str(exc)[:300]})


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    cert = Path.home() / ".mkcert" / "localhost.pem"
    key = Path.home() / ".mkcert" / "localhost-key.pem"
    scheme = "http"
    if cert.exists() and key.exists():
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(str(cert), str(key))
        server.socket = ctx.wrap_socket(server.socket, server_side=True)
        scheme = "https"
    log(f"AI Tutor listening on {scheme}://127.0.0.1:{port} "
        f"(voice: {TTS_VOICE}, LM: {LM_BASE_URL})")
    threading.Thread(target=ensure_brain, kwargs={"reason": "startup"},
                     daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log("Shutting down.")


if __name__ == "__main__":
    main()
