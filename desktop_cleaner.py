'''
This project checks the desktop and if there is a new file or folder or program on it, 
besides the ones already there, it moves it to a specific folder named "Desktop Dump"
'''

from pathlib import Path
import shutil

# Defining the destination path
destination_path = Path(r"C:\Users\psoma\OneDrive\Υπολογιστής\Ο Φάκελός μου\Desktop Dump")

# Defining the dekstop path
desktop_path = Path(r"C:\Users\psoma\OneDrive\Υπολογιστής")

# Defining the existing structure of the desktop, i.e. which folders/files are allowed on the desktop
existing_desktop_structure = [
    "desktop.ini",
    "DAX Studio.lnk",
    "GitHub Desktop.lnk",
    "SQL Server.lnk",
    "Visual Studio Code.lnk",
    "whatever.txt",
    "Ο Φάκελός μου"]

# Looping through each item on the desktop and checking if it is not part of the existing structure
# If not, it is moved to the destination
for item in list(desktop_path.iterdir()):
    if item.name not in existing_desktop_structure:
        try:
            shutil.move(item, destination_path)
        except OSError:
            pass
