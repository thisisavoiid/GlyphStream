from video_frame_splitter import VideoFrameSplitter
from frame_data_parser import FrameDataParser
from parsed_video_data_saver import ParsedVideoDataSaver
from parsed_video_data_loader import ParsedVideoDataLoader
from video import Video
from pathlib import Path
import numpy as np
import time
from typing import Callable
from executable import Executable
from helper import colorize, clear_terminal
from frame import Frame
from blessed import Terminal
import os
import sys

def start_video_encoding_flow():
    video_path: str = input("[GLYPHSTREAM] Provide input path: ").strip('"').strip("'")
    
    print(video_path)
    if (not os.path.exists(video_path)):
        raise Exception("Invalid video path. Check if file exists and run again.")
    
    print("[GLYPHSTREAM] Video found!")
    
    desired_size: str = input(f"[GLYPHSTREAM] Set your desired size to resize the video to. (Format required: WIDTHxHEIGHT): ")
    
    target_width: int = 0
    target_height: int = 0
    
    try:
        args: list[str] = desired_size.split("x", 1)
        
        target_width = int(args[0])
        target_height = int(args[1])
        
        if (not target_height.is_integer() or not target_width.is_integer()):
            raise Exception("Invalid size provided.")
        
        if (target_width > 80 or target_width < 10):
            raise Exception("Invalid width provided. (Range: 10-80)")
        
        if (target_height > 150 or target_height < 25):
            raise Exception("Invalid height provided. (Range: 25-150)")
        
    except:
        raise Exception("An error occured while parsing desired resize dimensions. Try again.")
        
    desired_fps: str = input("[GLYPHSTREAM] Set your desired FPS (Best range: 5-30): ")
        
    if (not desired_fps.isnumeric()):
        raise Exception("Invalid FPS provided. Needs to be numeric.")

    if (int(desired_fps) < 1):
        raise Exception("Invalid FPS provided. Value mustn't be lower than 1.")
        
    print("[GLYPHSTREAM] Encoding video with desired settings. Please wait...")
    
    start_time = time.time()

    print("[GLYPHSTREAM] Splitting frames...")
    frame_splitter: VideoFrameSplitter = VideoFrameSplitter()
    frames_raw: list[np.ndarray] = frame_splitter.get_frames_from_video(video_path, (target_width, target_height))
    print("[GLYPHSTREAM] Done.")
    
    print("[GLYPHSTREAM] Parsing frame data...")
    data_parser: FrameDataParser = FrameDataParser()
    video: Video = data_parser.parse_data(frames_raw, int(desired_fps))
    print("[GLYPHSTREAM] Done.")
    
    print("[GLYPHSTREAM] Saving parsed data...")
    parsed_data_saver: ParsedVideoDataSaver = ParsedVideoDataSaver()
    file_location: Path = parsed_data_saver.save_data(sys.path[0], video, os.path.split(video_path)[1].split(".", 1)[0])
    print("[GLYPHSTREAM] Done.")
    
    end_time = time.time()
    
    print(f"[GLYPHSTREAM] Encoding process has finished! Took: {round(end_time-start_time, 3)}s.")
    print(f"[GLYPHSTREAM] Your encoded file has been saved to '{file_location.absolute()}'.")

def start_video_playing_flow():
    data_path: str = input("[GLYPHSTREAM] Provide input path: ").strip('"').strip("'")
    
    if (not os.path.exists(data_path)):
        raise Exception("Invalid .glyph data file path. Check if file exists and run again.")
        
    print("[GLYPHSTREAM] Decoding video...")
    
    start_time = time.time()
    parsed_video_loader: ParsedVideoDataLoader = ParsedVideoDataLoader()
    decoded_video_data = parsed_video_loader.load_data(data_path)
    end_time = time.time()
    
    width: int = 0
    height: int = 0
    
    target_fps: int = 30 # FALLBACK
    frames: list[Frame] = []
    
    try:
        width, height = decoded_video_data.width, decoded_video_data.height
    except AttributeError:
        raise Exception("Couldn't parse video dimensions. Try again.")
    
    try:
        frames = decoded_video_data.frames
    except AttributeError:
        print("[GLYPHSTREAM] Old .glyph version detected. Please encode the file again for more features.")

    try:
        target_fps = decoded_video_data.target_fps
    except AttributeError:
        print("[GLYPHSTREAM] Old .glyph version detected. Please encode the file again for more features.")
    
    print(f"[GLYPHSTREAM] Finished! Took: {round(end_time-start_time, 3)}s")
    print(f"[GLYPHSTREAM] Parsed {len(decoded_video_data.frames)} Frames")
    print(f"[GLYPHSTREAM] Video dimensions: {decoded_video_data.width}x{decoded_video_data.height}")
    print(f"[GLYPHSTREAM] FPS: {decoded_video_data.target_fps}")
    
    time.sleep(3.0)
    
    clear_terminal()
        
    print(f"[GLYPHSTREAM] Initializing player...")
    
    if not frames:
        raise Exception("No frames found. Aborted video player.")  
    
    terminal: Terminal = Terminal()
    
    frame_idx: int = 0
    frame_delay: float = 1 / target_fps
    
    frame_buffer: str = ""
    
    clear_terminal()
    
    with terminal.hidden_cursor():
        try:
            while True:
                if (frame_idx >= len(frames)):
                    frame_idx = 0
                frame_buffer = ""
                current_frame = frames[frame_idx]
                rows: list[str] = []
                for y in range(height):
                    row_chars = [colorize(" ", current_frame.pixels[y*width+x].color) for x in range(width)]
                    rows.append("".join(row_chars))
                frame_buffer = "\n".join(rows)
                print(terminal.move_xy(0,0) + frame_buffer, end="", flush=True)
                time.sleep(frame_delay)
                frame_idx+=1
        except KeyboardInterrupt:
            pass
        
options: dict[str, Callable] = {
    "Encode video": start_video_encoding_flow,
    "Play video": start_video_playing_flow
}

class GlyphStream(Executable):
    def execute(self) -> None:
        super().execute()
        print("[GLYPHSTREAM] Welcome to GlyphStream. Which action do you want to proceed with?\n")
        for i, option in enumerate(options, 1):
            print(f"[{i}] -> {str(option).upper()}")
        choice: str = input("\nChoose: ")
        if (not choice.isnumeric()):
            raise Exception("Invalid argument passed.")
        if (not int(choice)-1 in range(0, len(options))):
            raise Exception("Invalid argument passed.")
        clear_terminal()
        options[list(options.keys())[int(choice)-1]]()
