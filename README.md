# Desktop Cleaner

A Python script that keeps the Windows desktop tidy. Anything that isn't on an allowed list gets moved to a "Desktop Dump" folder.

## Setup

Requires Windows and Python 3.9+, plus the `send2trash` package (`pip install send2trash`).

1. In `desktop_cleaner.py`, set `desktop_path`, `destination_path`, `existing_desktop_structure` and the log file path.
2. Create the destination folder.
3. Run `python desktop_cleaner.py`.

## What it does

- Moves anything not on the allowed list from the desktop to Desktop Dump, renaming on name clashes.
- Sends items that have been in Desktop Dump for 15 days or more to the recycle bin.
- Logs every move and deletion to `cleaner.log`.

## Run it automatically

Create a task in Windows Task Scheduler:

- **Program/script:** path to `pythonw.exe`
- **Add arguments:** path to `desktop_cleaner.py`, in quotes
- **Trigger:** daily, repeating every hour
