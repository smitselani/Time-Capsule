# Time Capsule — Letters to Your Future Self

A menu-driven Python program that stores messages as digital time capsules. Each capsule has a title, message, and unlock date. A message is displayed only on or after its unlock date.

## Features
- Create a capsule with a title, message, and unlock date (`DD-MM-YYYY`)
- Reject empty titles/messages, duplicate titles, invalid dates, and dates in the past
- View capsule titles, unlock dates, and Locked/Ready status without revealing messages
- Open ready capsules or see the days remaining for locked capsules
- Find the next capsule scheduled to unlock
- Save and load capsules using `capsules.json`

## Run
Python 3.9+ is recommended. No third-party packages are required.

```bash
python main.py
```

## Data and lock behavior
The JSON file stores each title, message, and unlock date. The program checks the current date every time a capsule is opened, including after a restart. Locked messages are never printed by the listing or next-unlock options.

**Important limitation:** The messages are stored as readable text in `capsules.json`. The date lock is enforced by this program only; anyone who opens the file directly can read them. Do not store private or sensitive information.

## Files
- `main.py` — menu and user interaction
- `time_capsule.py` — `Capsule` class, manager, date checks, and file handling
- `capsules.json` — sample saved capsules
- `screenshots/` — illustrative sample menu/output screenshots

## Screenshots
The screenshots are illustrative examples. If your instructor requires proof of execution, run the program and capture your own terminal screenshots.
