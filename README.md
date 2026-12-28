# The Engineer Girl Era 🌸

**Personal academic and career productivity dashboard**

> Romanticize the process. Engineer your future. Become her.

## Project overview

The Engineer Girl Era is a single-page web application designed for engineering students to organize academic responsibilities, study time, personal development and career planning in one cohesive dashboard.

### Main idea and objective

University students manage deadlines, lectures, grades, internship applications and habits across disconnected tools. The objective is to bring those workflows into one customizable application and make progress visible through simple analytics, personalized trackers and a reward system.

## Main functionality

| Module | Functionality |
| --- | --- |
| Home dashboard | Daily goals, deadlines, countdowns, study streaks and a productivity score. |
| Calendar | Displays dated assignments, exams and events in a monthly view. |
| Courses & GPA | Stores courses, credits and grades, and calculates a credit-weighted average on the entered grade scale. |
| Assignments & exams | Tracks assignments, projects, laboratory work, due dates and exam countdowns. |
| Study Lab | Configurable Pomodoro timer, study minutes, streaks and a study session planner. |
| Timetable & Notes | Organizes weekly classes, course notes and reminders. |
| Career HQ | Internship pipeline, networking, skills, certifications, CV checklist, interview preparation and portfolio achievements. |
| Personal development | Habits, monthly challenges, vision board, journal and gratitude tracking. |
| Garden & rewards | Gamified milestones, badges, points and customizable rewards. |

The dashboard also supports a midnight theme and JSON backup export.

## Tools and technologies

| Technology | Role in the project |
| --- | --- |
| HTML5 | Dashboard structure, forms and components |
| CSS3 | Responsive layout, themes and visual feedback |
| Vanilla JavaScript | Tracker configuration, view routing, calculations, calendar and timer |
| Python 3 standard library | Local HTTP server without additional dependencies |
| JSON & Web Storage | Data storage, progress and backup export |
| Git & GitHub Actions | Version control and automated GitHub Pages deployment |

## System architecture

```mermaid
flowchart LR
    U["Student"] --> UI["Single-page dashboard"]
    UI --> MOD["Configurable tracker modules"]
    MOD --> MET["GPA, habits and progress calculations"]
    UI --> LS["Browser localStorage"]
    UI -->|"GET / PUT api/state (local mode)"| PY["Python HTTP server"]
    PY --> JSON["JSON state and backup"]
```

- **Front end:** Reusable tracker definitions generate forms and views, while JavaScript processes goals, metrics and dates.
- **Local back end:** Python serves the UI and provides a lightweight JSON state endpoint.
- **Persistence:** Progress is saved in localStorage. The local Python server also saves it in `data/state.json` and keeps the previous state as `state.json.bak`. The static GitHub Pages deployment does not run the back end.

## Repository structure

```text
The-Engineer-Girl-Era/
├── public/index.html       # UI, tracker definitions and dashboard logic
├── server.py              # Local server and persistence endpoint
├── data/                  # Local state and backup
└── .github/workflows/     # GitHub Pages deployment
```

## Setup and usage

**Prerequisites:** Python 3 and a modern browser.

1. Clone this repository or download its ZIP.
2. Open Terminal inside the project directory.
3. Start the application:

```bash
python3 server.py
```

4. Follow the URL printed in Terminal (normally `http://localhost:5173`). The server selects another available port if necessary. Press `Ctrl+C` to stop.

No additional Python packages are required.

## Example user journey and verification

1. Add a course with a grade and credit value; check the credit-weighted average.
2. Create an assignment and exam; check that they appear in the calendar and deadlines.
3. Start a focus session in Study Lab and review the minutes logged.
4. Create an internship entry and move it through the application stages.
5. Switch between light and midnight mode and export a JSON backup.

**Customization:** Add a tracker definition to `C` in `public/index.html` (fields, and `ck:1` for checkboxes), then register it through `panel('key','Title')` in a page.

## Engineering concepts demonstrated

- Reusable configuration-driven UI components.
- Client-side routing, forms and state management.
- Calendar logic, weighted averages, timer and progress calculations.
- Lightweight client-server communication and local persistence.
- User-centered design, information organization and gamification.

## Scope and future improvements

The application is designed for personal use, not multi-user collaboration or cloud synchronization. Future ideas include automated test coverage, richer progress visualization and an optional authenticated sync service. Keep real notes, study records and backup files private when publishing updates.
