# Desktop Cleaner

A Python script that keeps the Windows desktop tidy. Anything that isn't on an allowed list gets moved to a "Desktop Dump" folder.

## Setup

Requires Windows and Python 3.9+, plus the `send2trash` package (`pip install send2trash`).

1. In `desktop_cleaner.py`, set `desktop_path`, `destination_path`, `existing_desktop_structure` and the log file path.
2. Create the destination folder.
3. Run `python desktop_cleaner.py`.

## Run it automatically

Create a task in Windows Task Scheduler:

- **Program/script:** path to `pythonw.exe`
- **Add arguments:** path to `desktop_cleaner.py`, in quotes
- **Trigger:** daily, repeating every hour

## How it works

First, any item that has been in the destination folder for 15 days or more is sent to the recycle bin. The age is counted from the day the item arrived, because the script resets its modified time when it moves it.

Then the script takes a snapshot of the desktop as a list and goes through every item one at a time. Any item whose name is not in `existing_desktop_structure` is moved to the destination folder.

If an item with the same name already exists in the destination folder, the moved item gets a counter added to its name instead of being overwritten. For example, `file1.txt` becomes `file10.txt`, then `file11.txt`, and so on.

Every move and every deletion is written to `cleaner.log`.

## Changelog

- Items older than 15 days in the destination folder are sent to the recycle bin.
- Every move and deletion is logged to `cleaner.log`.
- Duplicate names are handled with a counter, so nothing in the destination folder is overwritten.
- The `try`/`except OSError` block was removed, so errors while moving an item are no longer silently ignored.
- Added explanatory comments throughout the script.
