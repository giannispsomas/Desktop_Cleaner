'''
This project checks the desktop and if there is a new file or folder or program on it, 
besides the ones already there, it moves it to a specific folder named "Desktop Dump"
'''

from pathlib import Path
import shutil

# Path of the desktop (the folder we clean up)
desktop_path = Path(r"C:\Users\ ... enter your desktop path")

# Path of the folder where everything that does not belong on the desktop is moved
destination_path = Path(r"C:\Users\ ... enter your destination path \Desktop Dump")

# Names of the files/folders that are allowed to stay on the desktop
existing_desktop_structure = [
    "desktop.ini",
    "Visual Studio Code.lnk",
    "enter any other files or folders you may have in your desktop"]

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