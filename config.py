from pathlib import Path
from dataclasses import dataclass
import platform
import os

def get_appdata_path():
    if platform.system() == "Windows":
        return Path(os.getenv("LOCALAPPDATA"))
    elif platform.system() == "Darwin":
        # MacOS
        pass

@dataclass()
class Game:
    name: str
    save_folder: str | Path
    file_pattern: list[str]

GAMES = {
    "clair_obscur": Game(
        name="Clair Obscur: Expedition 33",
        save_folder=Path(get_appdata_path(), "Sandfall", "Saved", "SaveGames"),
        file_pattern=["sav"]
    )
}