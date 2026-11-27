
import os
import shutil
from pathlib import Path
from datetime import datetime

def backup_logs():
    source = Path("system_v2.log")
    folder = Path("backups_v2")

    if not source.exists():
        print("Log file does not exist")
        return

    folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    destination = folder / f"system_v2_{timestamp}.log"

    shutil.copy2(source, destination)

    size = os.path.getsize(destination)

    print("Backup successful")
    print("Location:", destination)
    print("File size:", size, "bytes")

if __name__ == "__main__":
    backup_logs()
