import numpy as np
from pixel import Pixel
from dataclasses import dataclass

@dataclass
class Frame:
    pixels: list[Pixel]