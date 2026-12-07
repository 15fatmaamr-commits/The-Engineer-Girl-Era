# The Engineer Girl Era 🌸
Romanticize the process. Engineer your future. Become her.

## Launch (macOS)
1. Open Terminal, then: `cd ~/Downloads/engineer-girl-era`  (wherever you unzipped it)
2. Run: `python3 server.py`
3. Your browser opens at http://localhost:5173 — press Ctrl+C in Terminal to stop.

No installs, no dependencies — only Python 3 (if macOS offers to install "Command Line Tools", say yes).

## Where things live
- `public/index.html` — the whole app: styles at top, then data config (`C`), pages (`PAGES`), quotes/affirmations/badges.
- `server.py` — serves the app and saves your data to `data/state.json` (previous save kept as `state.json.bak`).
- Tap 💾 in the sidebar for a JSON backup download. 🌙 toggles midnight mode.

## Customize
Add a new tracker: add an entry to `C` (fields, `ck:1` for checkboxes) and call `panel('key','Title')` inside any page.
