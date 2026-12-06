import subprocess
from color import Color

def clear_terminal() -> None:
    subprocess.run("cls", shell=True)
    
def colorize(char: str, color: Color) -> str:
    return f"\033[48;2;{color.r};{color.g};{color.b}m{char}\033[0m"