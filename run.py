import subprocess
import sys
import importlib.util
from helper import clear_terminal

REQUIRED = [
    "numpy",
    "opencv-python",
    "blessed",
]

def is_installed(package: str) -> bool:
    import_name = {
        "opencv-python": "cv2",
    }.get(package, package)
    
    return importlib.util.find_spec(import_name) is not None

def install_missing():
    missing = [pkg for pkg in REQUIRED if not is_installed(pkg)]
    
    if not missing:
        print("[GLYPHSTREAM] All required packages are already installed.")
        return
    
    print("[GLYPHSTREAM] Installing missing packages:")
    for pkg in missing:
        print(f"  - {pkg}")
    
    subprocess.check_call([
        sys.executable, "-m", "pip", "install", "--upgrade", *missing
    ])
    print("[GLYPHSTREAM] Installation finished.\n")

if __name__ == "__main__":
    try:
        install_missing()
        print("[GLYPHSTREAM] Starting GlyphStream...\n")
        clear_terminal()
        from glyphstream import GlyphStream
        GlyphStream().execute()
    except Exception as e:
        print(f"[GLYPHSTREAM] A fatal error occured while running GlyphStream:\n{e}")
    
    keep_alive = input("\nPress Enter to exit...")