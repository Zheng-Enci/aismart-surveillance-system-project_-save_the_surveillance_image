import os

import threading

download_source = "https://pypi.tuna.tsinghua.edu.cn/simple"

os.system(
        f'pip install tqdm==4.67.1'
        f'{'' if download_source is None else f' -i {download_source}'}'
)
from tqdm import tqdm

def install_package(
        install_requires_pbar_in: tqdm, threading_lock_in: threading.Lock,
        package_name_and_version_in: str, download_source_in: str = None,
):
    os.system(
        f'pip install {package_name_and_version_in}'
        f'{'' if download_source_in is None else f' -i {download_source_in}'}'
    )
    with threading_lock_in:
        install_requires_pbar_in.update(1)

install_requires = [
    'opencv-python==4.12.0.88',
    'imagehash==4.3.2'
]

install_requires_pbar = tqdm(
    desc = "Installing dependencies",
    total = len(install_requires),
)
threading_lock = threading.Lock()

for package_name_and_version in install_requires:
    threading.Thread(
        target = install_package,
        args = (
            install_requires_pbar, threading_lock, package_name_and_version, download_source
        ),
    ).start()


