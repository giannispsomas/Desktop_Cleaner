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

## How it works

The script takes a snapshot of the desktop as a list, then goes through every item one at a time. Any item whose name is not in `existing_desktop_structure` is moved to the destination folder.

If an item with the same name already exists in the destination folder, the moved item gets a counter added to its name instead of being overwritten. For example, `file1.txt` becomes `file10.txt`, then `file11.txt`, and so on.

## Changelog

- Duplicate names are handled with a counter, so nothing in the destination folder is overwritten.
- The `try`/`except OSError` block was removed, so errors while moving an item are no longer silently ignored.
- Added explanatory comments throughout the script.
