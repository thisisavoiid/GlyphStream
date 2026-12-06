from video import Video
import pickle
from pathlib import Path

class ParsedVideoDataSaver():
    def save_data(self, path: str, video_data: Video, file_name: str) -> Path:
        full_path: Path = Path(path) / f"{file_name}.glyph"
        with open(full_path, "wb") as file:
            pickle.dump(video_data, file, pickle.HIGHEST_PROTOCOL)
            file.close()
        return full_path
    