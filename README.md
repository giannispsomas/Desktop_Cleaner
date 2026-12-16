# Desktop Cleaner

A Python script that keeps the Windows desktop tidy. Anything that isn't on an allowed list gets moved to a "Desktop Dump" folder.

## Setup

Requires Windows and Python 3.9+. No extra packages are needed.

1. In `desktop_cleaner.py`, set `desktop_path`, `destination_path` and `existing_desktop_structure`.
2. Create the destination folder.
3. Run `python desktop_cleaner.py`.

## Run it automatically

Create a task in Windows Task Scheduler:

- **Program/script:** path to `pythonw.exe`
- **Add arguments:** path to `desktop_cleaner.py`, in quotes
- **Trigger:** daily, repeating every hour
