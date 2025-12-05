from config import Game
from pathlib import Path
import os

def get_saved_files(game: Game):
    savings = []
    
    for root, dirs, files in os.walk(game.save_folder):
        for file in files:
            if file.split(".")[-1] not in game.file_pattern:
                continue
            
            savings.append(Path(root, file))
    
    return savings