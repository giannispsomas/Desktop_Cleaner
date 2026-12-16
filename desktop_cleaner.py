'''
This project checks the desktop for any new files/directories/programs on it besides the ones specified, and moves them to a specific folder named "Desktop Dump"
'''

from pathlib import Path
import shutil

# Defining the desktop path
desktop_path = Path(r"C:\Users\ ... enter your desktop path")

# Defining the destination path
destination_path = Path(r"C:\Users\ ... enter your destination path \Desktop Dump")

# Defining the existing structure of the desktop, i.e. which folders/files are allowed on the desktop
existing_desktop_structure = [
    "desktop.ini",
    "Visual Studio Code.lnk", 
    "enter any other files or folders you may have in your desktop"]

# Looping through each item on the desktop and checking if it is not part of the existing structure
# If not, it is moved to the destination
for item in list(desktop_path.iterdir()):
    if item.name not in existing_desktop_structure:
        try:
            shutil.move(item, destination_path)
        except OSError:
            pass
