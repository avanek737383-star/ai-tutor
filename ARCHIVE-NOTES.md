# Archive notes

This repository is a clean snapshot of the AI Tutor, pushed December 5, 2026.
The source of truth remains the original project folder on Andrew's Mac
(`~/Documents/AI Projects/AI-Tutor/`). The project's own README.md is included
unchanged; this file only documents the archive.

Contents: `server.py` (the tutor server), `index.html` (the UI),
`AI Tutor.command` (the launcher), and `kb/` — the knowledge base of course
study guides the tutor answers from.

## Excluded from this snapshot

- All `*.bak-*` files — dated hand backups of the server, page, and launcher.
- `__pycache__/` — compiled Python bytecode.

A secrets audit found no credentials or keys in the code (it talks to a local
model server).
