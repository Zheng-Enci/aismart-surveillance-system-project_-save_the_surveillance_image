import os
import threading

from config import Config
from models.cameras.hikvision_ds_2de3q140my_t_glse_4mm_camera import HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera

config = Config()

for camera_url, camera_location, min_frame_hash_diff in config.camera_url_and_location:
    image_save_directory = os.path.join(
        config.project_root_directory_path,
        'static',
        'images',
    )
    os.makedirs(image_save_directory, exist_ok = True)
    os.makedirs(os.path.join(config.project_root_directory_path, 'logs'), exist_ok = True)
    hikvision_ds_2de3q140my_t_glse_4mm_camera = HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera(
        rtsp_url = camera_url,
        location = camera_location,
        save_directory = image_save_directory,
        log_file_path = os.path.join(
            config.project_root_directory_path,
            'logs',
            f'{camera_location}.log',
        ),
        min_frame_hash_diff = min_frame_hash_diff,
    )
    threading.Thread(
        target = hikvision_ds_2de3q140my_t_glse_4mm_camera.strat_saving,
    ).start()
