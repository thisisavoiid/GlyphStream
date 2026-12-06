import numpy as np
from video import Video
from frame import Frame
from pixel import Pixel
from color import Color

class FrameDataParser():
    def parse_data(self, data: list[np.ndarray], target_fps=15) -> Video:
        frames: list[Frame] = []
        height: int = 0
        width: int = 0
        for stream_frame in data:
            height, width, _ = stream_frame.shape
            pixels: list[Pixel] = []
            for y in range(height):
                for x in range(width):
                    r: int = int(stream_frame[y][x][2])
                    g: int = int(stream_frame[y][x][1])
                    b: int = int(stream_frame[y][x][0])
                    color = Color(r, g, b)
                    pixel = Pixel(color)
                    pixels.append(pixel)
            frame: Frame = Frame(pixels)
            frames.append(frame)
        video: Video = Video(frames, target_fps, height, width)
        return video

