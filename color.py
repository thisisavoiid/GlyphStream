from dataclasses import dataclass

@dataclass
class Color():
    r: int
    g: int
    b: int
  
    def __str__(self) -> str:
        return f"(R: {self.r}, G: {self.g}, B: {self.b})"