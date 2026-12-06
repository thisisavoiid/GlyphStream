from video import Video
import pickle
from pathlib import Path

class ParsedVideoDataSaver():
    def save_data(self, path: str, video_data: Video) -> Path:
        full_path: Path = Path(path) / "video_data.glyph"
        with open(full_path, "wb") as file:
            pickle.dump(video_data, file, pickle.HIGHEST_PROTOCOL)
            file.close()
        return full_path
    