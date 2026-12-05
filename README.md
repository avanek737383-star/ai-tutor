# AI Tutor

A speaking animated tutor companion. You talk (or type); it explains your
class material back out loud, grounded in your own study guides.

## Slice 1 (built Dec 3, 2026)

- **Companion orb** with four animated states:
  - *waiting* — gentle breathing
  - *listening* — wobble + a ring that reacts to your live mic level
  - *thinking* — slow pulse while the model works
  - *speaking* — pulses with the **actual amplitude** of the tutor's voice
    (WebAudio analyser on the TTS playback, not a canned animation)
- **Voice in:** Chrome speech recognition (🎤 Talk button); typing always works.
- **Voice out:** Microsoft Edge neural TTS (server-side), voice configurable.
- **Brain:** LM Studio on this Mac (OpenAI-compatible API at 127.0.0.1:1234).
- **Grounding:** keyword retrieval over `kb/` — top matching chunks from the
  study guides are injected into the prompt; the tutor says so when the
  guides don't cover a question.

## Run it

Double-click **AI Tutor.command** (also in the MyApps picker). It starts the
server on port **8470** if needed and opens the page as a Chrome tab.
LM Studio must be running with a model loaded for answers.

## Configure

Everything lives in the `CONFIG` block at the top of `server.py`:

| Setting | Default |
| --- | --- |
| Port | 8470 |
| LM Studio base URL | http://127.0.0.1:1234/v1 |
| Model | blank = auto-detect first chat model loaded |
| TTS voice | en-US-AvaNeural |
| TTS engine | AI-Roundtable `tts-venv`, invoked as `python -m edge_tts` (the venv's `edge-tts` script has a broken shebang) |

## Add study material

Drop more `.md` files into `kb/` and restart the server — they're chunked
and indexed at startup.

## Not yet (slice 2)

Quiz-back mode: the tutor asks *you* questions, grades your answers, and
re-teaches what you miss.
