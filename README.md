# TypeMaster — 3D Typing Race

A Flask-powered typing racing game for four cars: you versus three AI opponents.

## Features
- Perspective 3D-style race track built with CSS (no game engine required)
- Four racers: player + three AI opponents
- Live typing, WPM, accuracy, timer and progress
- Easy / Medium / Hard difficulty
- Countdown start, race finish and results overlay
- Local SQLite leaderboard
- Responsive layout and keyboard-friendly controls

## Run on Windows
1. Install Python 3.10 or newer.
2. Extract this folder.
3. Double-click `run.bat`, or run these commands in Command Prompt:

```bat
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

4. Open http://127.0.0.1:5000

## Run manually on macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000

## How to play
- Select a difficulty and press **Start Race**.
- Wait for the 3-2-1 countdown.
- Type the displayed text into the typing box.
- Correct characters move your car forward; errors reduce accuracy.
- Beat the three AI racers to win.
- Enter a name after the race to save your result to the local leaderboard.

The race simulation and AI opponents run in the browser. Flask stores completed results in `typemaster.db`.


## Expanded 100K+ source build
- Includes a 100,000-entry unique Python race-prompt bank in `data/race_prompt_bank.py`.
- The Flask `/api/prompt?difficulty=easy|medium|hard` endpoint serves prompts from the bank.
- The browser fetches a prompt from Flask at race start, with local fallback prompts if offline.
- Run `python tools/count_loc.py` to count non-blank source lines.
- Run `python -m unittest discover -s tests` to validate the prompt bank.


## Production service expansion
The `services/` package contains reusable race-state, payload validation, player progression, achievement, matchmaking, daily challenge, replay, statistics, leaderboard, practice planning, settings, and tournament modules. The Flask application exposes health, player-statistics, and full-leaderboard endpoints. Browser modules add privacy-conscious telemetry (no passage text), accessibility preferences, and versioned local settings.

Run the source counter with `python tools/count_loc.py`. The prompt corpus is data; use an evaluator that excludes `data/race_prompt_bank.py` and tests when comparing production application LOC.
