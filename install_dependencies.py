"""
依赖安装模块
用于自动安装项目所需的Python依赖包，支持多线程并发安装以提高效率
"""

import os

import threading

# 使用清华大学镜像源加速pip包下载
download_source = "https://pypi.tuna.tsinghua.edu.cn/simple"

# 先安装tqdm进度条库（用于显示安装进度）
os.system(
        f'pip install tqdm==4.67.1'
        f'{'' if download_source is None else f' -i {download_source}'}'
)
from tqdm import tqdm


def install_package(
        install_requires_pbar_in: tqdm, threading_lock_in: threading.Lock,
        package_name_and_version_in: str, download_source_in: str = None,
):
    """
    安装单个Python包的函数
    
    参数:
        install_requires_pbar_in: 进度条对象，用于更新安装进度
        threading_lock_in: 线程锁，用于保证进度条更新的线程安全
        package_name_and_version_in: 要安装的包名和版本号（如：opencv-python==4.12.0.88）
        download_source_in: 可选的下载源镜像地址
    """
    os.system(
        f'pip install {package_name_and_version_in}'
        f'{'' if download_source_in is None else f' -i {download_source_in}'}'
    )
    # 使用线程锁安全地更新进度条
    with threading_lock_in:
        install_requires_pbar_in.update(1)

# 项目所需依赖包列表（包含精确版本号以确保兼容性）
install_requires = [
    'opencv-python==4.12.0.88',  # OpenCV库，用于视频流处理和图像操作
    'imagehash==4.3.2'  # 图像哈希库，用于计算帧之间的相似度
]

# 创建进度条，显示安装进度
install_requires_pbar = tqdm(
    desc = "Installing dependencies",
    total = len(install_requires),
)
# 创建线程锁，确保多线程环境下进度条更新的安全性
threading_lock = threading.Lock()

# 为每个依赖包创建独立的安装线程，实现并发安装
for package_name_and_version in install_requires:
    threading.Thread(
        target = install_package,
        args = (
            install_requires_pbar, threading_lock, package_name_and_version, download_source
        ),
    ).start()


