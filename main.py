"""
智能监控系统主程序
用于启动多个摄像头线程，实时监控并保存有变化的监控画面
"""

import os
import threading

from config import Config
from models.cameras.hikvision_ds_2de3q140my_t_glse_4mm_camera import HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera
from utils.image_cleaner import ImageCleaner

# 初始化配置对象
config = Config()

# 初始化图像清理类并启动
# 使用config.py中的配置参数
cleaner = ImageCleaner(
    min_free_space = config.min_disk_free_space,
    check_interval = config.check_disk_free_space_interval_seconds,
    image_directory = config.image_save_directory_path
)

# 创建并启动图像清理线程
cleaner_thread = threading.Thread(
    target = cleaner.start_cleaning,
    daemon = True
)
cleaner_thread.start()
print(f"图像清理服务已启动，监控目录：{config.image_save_directory_path}")
print(f"最小剩余空间阈值：{config.min_disk_free_space / (1024 * 1024 * 1024):.2f} GB")
print(f"检查时间间隔：{config.check_disk_free_space_interval_seconds} 秒")


# 遍历配置中的所有摄像头，为每个摄像头创建独立的监控线程
for camera_url, camera_location, min_frame_hash_diff in config.camera_url_and_location:
    # 创建图像保存目录（如果不存在）
    os.makedirs(config.image_save_directory_path, exist_ok = True)
    # 创建日志目录（如果不存在）
    os.makedirs(os.path.join(config.project_root_directory_path, 'logs'), exist_ok = True)
    
    # 实例化海康威视DS-2DE3Q140MY-T-GLSE 4mm网络摄像头对象
    hikvision_ds_2de3q140my_t_glse_4mm_camera = HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera(
        rtsp_url = camera_url,  # RTSP视频流地址
        location = camera_location,  # 摄像头位置标识
        save_directory = config.image_save_directory_path,  # 图像保存目录
        log_file_path = config.log_directory_path,
        min_frame_hash_diff = min_frame_hash_diff,  # 最小帧哈希差异阈值
    )
    # 创建并启动独立的监控线程
    threading.Thread(
        target = hikvision_ds_2de3q140my_t_glse_4mm_camera.strat_saving,
    ).start()
