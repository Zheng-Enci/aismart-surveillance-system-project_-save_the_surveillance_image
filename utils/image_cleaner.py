"""
图像清理类
用于监控磁盘剩余空间，并在空间不足时自动删除旧的监控图像
"""
import os
import shutil
import time

from utils.image_utils import ImageUtils


class ImageCleaner:
    """
    图像清理类

    功能：
    - 定期检查磁盘剩余空间
    - 当磁盘空间不足时，自动删除旧的监控图像
    - 支持自定义磁盘空间阈值和检查时间间隔
    """

    def __init__(
            self,
            min_free_space: int,
            check_interval: int,
            image_directory: str,
    ) -> None:
        """
        初始化图像清理对象

        参数:
            min_free_space: 磁盘最小剩余空间阈值（字节）
            check_interval: 磁盘空间检查时间间隔（秒）
            image_directory: 监控图像存储目录路径
        """
        # 磁盘最小剩余空间阈值（字节）
        self.min_free_space = min_free_space
        # 磁盘空间检查时间间隔（秒）
        self.check_interval = check_interval
        # 监控图像存储目录路径
        self.image_directory = image_directory

    def start_cleaning(self) -> None:
        """
        启动图像清理服务

        工作流程：
        1. 无限循环，定期检查磁盘空间
        2. 获取所有图像文件路径（按时间从早到晚排序）
        3. 如果磁盘空间不足，删除最旧的图像文件
        4. 重复步骤3直到磁盘空间充足
        5. 等待指定时间间隔后再次检查
        """
        # 无限循环，持续监控磁盘空间
        while True:
            # 获取所有图像文件路径（按时间从早到晚排序）
            image_file_paths = ImageUtils.get_image_files(self.image_directory)

            # 当磁盘空间不足时，持续删除最旧的图像文件
            while shutil.disk_usage(self.image_directory).free < self.min_free_space:
                # 删除最旧的图像文件（列表第一个元素）
                os.remove(image_file_paths.pop(0))

            # 释放内存，删除文件路径列表
            del image_file_paths

            # 等待指定时间间隔后再次检查
            time.sleep(self.check_interval)