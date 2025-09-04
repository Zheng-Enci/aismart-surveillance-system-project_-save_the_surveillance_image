import os
os.system('pip install tqdm==4.67.1')

from tqdm import tqdm

import threading

install_requires = [
    'opencv-python==4.12.0.88',
    'imagehash==4.3.2'
]
download_source = " -i https://pypi.tuna.tsinghua.edu.cn/simple"
install_requires_pbar = tqdm(
    desc = "Installing dependencies",
    iterable = install_requires,
)

for package in install_requires_pbar:
    threading.Thread(
        target = os.system,
        args = (f"pip install {package}" + download_source, )
    ).start()

