import time
import os
from pathlib import Path

def replicate():
    # Get Desktop path safely
    desktop = Path.home() / "Desktop"

    # Create Desktop folder if it doesn't exist
    desktop.mkdir(parents=True, exist_ok=True)

    i = 0

    while True:
        file_name = desktop / f"file_copy_{i}.txt"

        # Create file
        with open(file_name, "w") as f:
            f.write("This is a simulated hidden file.\n")

        # Hide file (Windows only)
        os.system(f'attrib +h "{file_name}"')

        print(f"Created: {file_name}")

        i += 1
        time.sleep(0.5)

replicate()