# The Engineer Girl Era 🌸

**Romanticize the process. Engineer your future. Become her.**

A personalized productivity dashboard for engineering students who want to organize goals, develop consistent study habits and make learning more enjoyable. The application combines a customizable browser interface with a lightweight Python server and local data persistence.

## Features

- Customizable dashboard pages and trackers.
- Progress, habits, study tools and motivational content in one place.
- Midnight mode and JSON backup download.
- Local saving and previous-state backup.

**Tech stack:** HTML · CSS · JavaScript · Python 3

## Run locally

Clone or download the repository, open Terminal inside the project directory, and run:

```bash
python3 server.py
```

Open <http://localhost:5173> if the browser doesn't open automatically. Press `Ctrl+C` to stop. Only Python 3 is needed; no extra dependencies.

## Where things live

- `public/index.html` — styles, data configuration (`C`), dashboard pages (`PAGES`), quotes, affirmations and badges.
- `server.py` — serves the app and saves progress.
- `data/state.json` — local progress data; the previous save is kept as `data/state.json.bak`.

Tap 💾 in the sidebar to export a JSON backup, and 🌙 for midnight mode. Keep real personal progress records and backups private when publishing updates.

## Customize

To add a new tracker, add an entry to `C` (fields; `ck:1` for checkboxes), then call `panel('key','Title')` inside a page.

## What this project demonstrates

Practical web development, interface design, lightweight client–server architecture, data persistence and turning an everyday problem into a usable application.
