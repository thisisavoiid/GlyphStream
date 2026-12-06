from glyphstream import GlyphStream
import traceback
import helper

try:
    helper.clear_terminal()    
    GlyphStream().execute()
except Exception as e:
    print(f"[GLYPHSTREAM] A fatal error occured while running GlyphStream:\n{e}")

keep_alive = input("Press any key to exit...")