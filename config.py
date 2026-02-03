"""
配置管理模块
用于管理项目的全局配置，包括项目根目录路径和摄像头配置信息
"""

import os


class Config:
    """
    配置类，用于存储和管理项目的全局配置信息
    """
    def __init__(self) -> None:
        """
        初始化配置对象
        自动获取项目根目录路径，并配置所有监控摄像头的参数
        """
        # 获取当前文件所在目录的绝对路径，作为项目根目录
        self.project_root_directory_path = os.path.dirname(os.path.abspath(__file__))
        
        # 摄像头配置列表，每个元素包含三个信息：
        # 1. RTSP视频流地址（格式：rtsp://用户名:密码@IP地址:端口/路径）
        # 2. 摄像头位置标识（用于区分不同的摄像头）
        # 3. 最小帧哈希差异阈值（用于判断画面是否发生变化，值越小越敏感）
        self.camera_url_and_location = [
            # ["rtsp://admin:AIfang0705@10.0.48.246:554/Streaming/Channels/101", 'Hall', 1],
            # ['rtsp://admin:AIfang0705@10.0.48.249:554/Streaming/Channels/101', 'Inside_106', 2],
            ['rtsp://admin:AIfang0705@10.0.48.247:554/Streaming/Channels/101', 'Outside_106', 2],
            ["rtsp://admin:AIfang0705@10.0.48.248:554/Streaming/Channels/101", 'SmartCar', 1],
        ]

        # 磁盘剩余最小空间 ( 50 GB )
        self.min_disk_free_space = 50 * 1024 * 1024 * 1024

        # 检查磁盘剩余空间时间间隔(一分钟)
        self.check_disk_free_space_interval_seconds = 60

        # 图像保存目录路径
        self.image_save_directory_path = os.path.join(self.project_root_directory_path, 'static/images')

        # 日志目录路径
        self.log_directory_path = os.path.join(self.project_root_directory_path, 'logs')

