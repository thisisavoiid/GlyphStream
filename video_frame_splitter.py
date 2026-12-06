import cv2
import numpy as np

class VideoFrameSplitter:
    def get_frames_from_video(self, path: str, target_frame_size: tuple) -> list[np.ndarray]:
        img_arr: list[np.ndarray] = []
        vc = cv2.VideoCapture(path)
        target_img_width: int = target_frame_size[0]
        target_img_height: int = target_frame_size[1]
        try:
            while True:
                success, img = vc.read()
                if not success or img is None:
                    break
                original_img_height, original_img_width, _ = img.shape
                if (original_img_height < target_img_height) or (original_img_width < target_img_width):
                    interpolation_mode = cv2.INTER_AREA
                elif (original_img_height > target_img_height) or (original_img_width > target_img_width):
                    interpolation_mode = cv2.INTER_CUBIC
                else:
                    interpolation_mode = cv2.INTER_LINEAR 
                resized = cv2.resize(img, target_frame_size, interpolation=interpolation_mode)
                img_arr.append(resized)
        finally:
            vc.release()
        return img_arr
