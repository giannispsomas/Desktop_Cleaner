'''
This project checks the desktop and if there is a new file or folder or program on it, 
besides the ones already there, it moves it to a specific folder named "Desktop Dump"
'''

from pathlib import Path
import shutil
import os
from send2trash import send2trash
import time
import logging

# Number of seconds in one day, used to convert seconds into days
SECONDS_IN_DAY = 86400

# The current time, taken once at the start so every calculation in this run uses the same value
CURRENT_TIME = time.time()

# Logging setup: every move and every deletion is written, with a timestamp, to cleaner.log
logging.basicConfig(
    filename=r"C:\Users\ ... enter where you want the log file \cleaner.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

# Path of the desktop (the folder we clean up)
desktop_path = Path(r"C:\Users\ ... enter your desktop path")

# Path of the folder where everything that does not belong on the desktop is moved
destination_path = Path(r"C:\Users\ ... enter your destination path \Desktop Dump")

# Names of the files/folders that are allowed to stay on the desktop
existing_desktop_structure = [
    "desktop.ini",
    "Visual Studio Code.lnk",
    "enter any other files or folders you may have in your desktop"]


# Cleanup step: runs BEFORE the moving step, so items that arrive in this run are never checked.
# For every item in Desktop Dump, count how many days passed since its last modified time.
# Because os.utime (below) resets that time when an item arrives, it means "days since arrival".
# If 15 or more days passed, send the item to the recycle bin (it can still be restored). Else, keep it.
for item in list(destination_path.iterdir()):
    # Last modified time of the item, in seconds
    last_modified_item_time = item.stat().st_mtime

    # Days passed = (now - last modified time) converted from seconds to days
    time_since_desktop_dump = (
        CURRENT_TIME - last_modified_item_time) / SECONDS_IN_DAY

    if time_since_desktop_dump >= 15:
        # Send to the recycle bin instead of deleting permanently
        send2trash(item)

        # Record the deletion in the log file
        logging.info(f"Send {item} to the recycle bin at {CURRENT_TIME}")

# Take a snapshot of everything on the desktop as a list.
# We need the list because we move items out of the desktop while looping,
# and looping directly over iterdir() could skip or repeat items.
# Go through every item (file or folder) on the desktop, one at a time
for item in list(desktop_path.iterdir()):

    # Only handle items that are NOT in the allowed list
    if item.name not in existing_desktop_structure:

        # The path the item would have inside the dump folder, with its original name
        target = destination_path / item.name

        # Counter used to build a new name if the original name is taken
        counter = 0

        # While something with that name already exists in the dump folder,
        # build a new name: name without suffix + counter + suffix.
        # Example: file1.txt -> file10.txt, then file11.txt, and so on.
        while target.exists():
            target = destination_path / f"{item.stem}{counter}{item.suffix}"
            counter += 1

        # Move the item to the dump folder. "target" is either the original name
        # (if it was free) or the first free new name found by the loop.
        shutil.move(item, target)

        # shutil.move keeps the original modified time, so reset it to "now".
        # This makes the 15-day countdown start from the day the item arrived in Desktop Dump.
        os.utime(target)

        # Record the move in the log file
        logging.info(f"Moved {item} from desktop to {target} at {CURRENT_TIME}")
