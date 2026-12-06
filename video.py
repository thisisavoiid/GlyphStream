import numpy as np
from frame import Frame
from dataclasses import dataclass

@dataclass
class Video():
    frames: list[Frame]
    target_fps: int
    height: int
    width: int