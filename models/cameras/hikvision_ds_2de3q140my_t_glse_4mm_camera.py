import datetime
import os
import time

import cv2
import imagehash
import numpy as np
from PIL import Image


class HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera:
    def __init__(
            self,
            rtsp_url: str,
            location: str,
            save_directory: str,
            log_file_path: str,
            min_frame_hash_diff: int,
    ) -> None:
         self.location = location
         self.rtsp_url = rtsp_url
         self.cap = cv2.VideoCapture(rtsp_url)
         self.log_file_path = log_file_path
         self.save_directory = save_directory
         self.min_frame_hash_diff = min_frame_hash_diff

         if not self.cap.isOpened():
             raise ValueError(f"Failed to open camera at {rtsp_url}")

         self.previous_frame_hash_object = ''
         self.previous_frame_save_second = None

    @staticmethod
    def get_hash_object_of_frame(frame: np.ndarray) -> imagehash.ImageHash:
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray_frame = Image.fromarray(gray_frame)
        frame_hash_value = imagehash.phash(gray_frame)
        return imagehash.hex_to_hash(str(frame_hash_value))


    def strat_saving(self):
        while True:
            if self.cap.isOpened():
                ret, frame = self.cap.read()
                if not ret:
                    with open(self.log_file_path, 'a') as f:
                        f.write(
                            f"{datetime.datetime.now()} Failed to read frame from camera {self.location}\n"
                        )
                    time.sleep(1)
                    continue
                self.previous_frame_hash_object = self.get_hash_object_of_frame(frame)
            else:
                self.cap = cv2.VideoCapture(self.rtsp_url)

            while self.cap.isOpened():
                ret, frame = self.cap.read()
                if not ret:
                    with open(self.log_file_path, 'a') as f:
                        f.write(
                            f"{datetime.datetime.now()} Failed to read frame from camera {self.location}\n"
                        )
                    break

                if datetime.datetime.now().second == self.previous_frame_save_second:
                    continue
                self.previous_frame_save_second = datetime.datetime.now().second

                current_frame_hash_object = self.get_hash_object_of_frame(frame)

                if current_frame_hash_object - self.previous_frame_hash_object > self.min_frame_hash_diff:
                    self.previous_frame_hash_object = current_frame_hash_object

                    year, month, day = datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day
                    hour, minute, second = datetime.datetime.now().hour, datetime.datetime.now().minute, datetime.datetime.now().second
                    current_frame_save_root = os.path.join(
                        self.save_directory,
                        self.location,
                        str(year), str(month), str(day),
                        str(hour), str(minute),
                    )
                    os.makedirs(current_frame_save_root, exist_ok = True)
                    current_frame_save_path = os.path.join(
                        current_frame_save_root,
                        str(second) + '.jpg'
                    )
                    cv2.imwrite(current_frame_save_path, frame)

            self.cap.release()









