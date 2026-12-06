import subprocess

def clear_terminal() -> None:
    subprocess.run("cls", shell=True)
    
def colorize(char: str, color: tuple[int, int, int]) -> str:
    return f"\033[48;2;{color[0]};{color[1]};{color[2]}m{char}\033[0m"