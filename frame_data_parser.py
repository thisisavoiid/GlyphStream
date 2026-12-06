import numpy as np
from video import Video
from frame import Frame

class FrameDataParser():
    def parse_data(self, data: list[np.ndarray], target_fps=15) -> Video:
        frames: list[Frame] = []
        height: int = 0
        width: int = 0
        for stream_frame in data:
            height, width, _ = stream_frame.shape
            pixel_colors: list[tuple[int, int, int]] = []
            for y in range(height):
                for x in range(width):
                    r: int = int(stream_frame[y][x][2])
                    g: int = int(stream_frame[y][x][1])
                    b: int = int(stream_frame[y][x][0])
                    color: tuple[int, int, int] = (r, g, b)
                    pixel_colors.append(color)
            frame: Frame = Frame(pixel_colors)
            frames.append(frame)
        video: Video = Video(frames, target_fps, height, width)
        return video

