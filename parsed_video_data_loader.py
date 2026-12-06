from video import Video
import pickle
from pathlib import Path

class ParsedVideoDataLoader():
    def load_data(self, path: str):
        full_path: Path = Path(path)
        with open(full_path, "rb") as file:
            content = pickle.load(file)
            file.close()
            return content