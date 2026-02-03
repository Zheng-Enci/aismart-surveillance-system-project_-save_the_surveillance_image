"""
图像工具类
提供图像文件路径查询、排序等功能
"""

import os
from typing import List


class ImageUtils:
    """
    图像工具类

    提供图像文件路径查询、排序等功能
    """

    @staticmethod
    def get_image_files(directory: str) -> List[str]:
        """
        获取指定目录下所有文件的路径

        参数:
            directory: 要搜索的目录路径
            extensions: 可选的文件扩展名列表，默认支持常见图像格式

        返回:
            List[str]: 所有图像文件的绝对路径列表
        """

        image_files = []

        for root, dirs, files in os.walk(directory):
            for file in files:
                image_files.append(os.path.join(directory, os.path.abspath(os.path.join(root, file))))

        # 按文件修改时间从早到晚排序
        image_files.sort(key=lambda x: os.path.getmtime(x))

        return image_files

