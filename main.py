"""
智能监控系统主程序
用于启动多个摄像头线程，实时监控并保存有变化的监控画面
"""

import os
import threading

from config import Config
from models.cameras.hikvision_ds_2de3q140my_t_glse_4mm_camera import HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera

# 初始化配置对象
config = Config()

# 遍历配置中的所有摄像头，为每个摄像头创建独立的监控线程
for camera_url, camera_location, min_frame_hash_diff in config.camera_url_and_location:
    # 构建图像保存目录路径：项目根目录/static/images/
    image_save_directory = os.path.join(
        config.project_root_directory_path,
        'static',
        'images',
    )
    # 创建图像保存目录（如果不存在）
    os.makedirs(image_save_directory, exist_ok = True)
    # 创建日志目录（如果不存在）
    os.makedirs(os.path.join(config.project_root_directory_path, 'logs'), exist_ok = True)
    
    # 实例化海康威视DS-2DE3Q140MY-T-GLSE 4mm网络摄像头对象
    hikvision_ds_2de3q140my_t_glse_4mm_camera = HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera(
        rtsp_url = camera_url,  # RTSP视频流地址
        location = camera_location,  # 摄像头位置标识
        save_directory = image_save_directory,  # 图像保存目录
        log_file_path = os.path.join(  # 日志文件路径
            config.project_root_directory_path,
            'logs',
            f'{camera_location}.log',
        ),
        min_frame_hash_diff = min_frame_hash_diff,  # 最小帧哈希差异阈值
    )
    # 创建并启动独立的监控线程
    threading.Thread(
        target = hikvision_ds_2de3q140my_t_glse_4mm_camera.strat_saving,
    ).start()
