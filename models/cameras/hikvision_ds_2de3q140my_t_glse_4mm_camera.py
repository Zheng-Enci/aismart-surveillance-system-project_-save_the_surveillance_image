"""
海康威视DS-2DE3Q140MY-T-GLSE 4mm网络摄像头监控类
用于从RTSP视频流中实时监控画面，并通过图像哈希算法检测画面变化，
只保存发生变化的监控画面，有效节省存储空间
"""

import datetime
import os
import time

import cv2
import imagehash
import numpy as np
from PIL import Image


class HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera:
    """
    海康威视网络摄像头监控类
    
    功能：
    - 连接RTSP视频流
    - 实时读取视频帧
    - 使用感知哈希算法计算帧之间的差异
    - 只保存发生变化的监控画面
    - 按时间层级（年/月/日/时/分/秒）组织存储目录
    """

    def __init__(
            self,
            rtsp_url: str,
            location: str,
            save_directory: str,
            log_file_path: str,
            min_frame_hash_diff: int,
    ) -> None:
        """
        初始化摄像头监控对象
        
        参数:
            rtsp_url: RTSP视频流地址（格式：rtsp://用户名:密码@IP地址:端口/路径）
            location: 摄像头位置标识（如：Hall、Inside_106、Outside_104）
            save_directory: 图像保存的基础目录路径
            log_file_path: 日志文件路径，用于记录错误信息
            min_frame_hash_diff: 最小帧哈希差异阈值，超过此值才认为画面发生变化
        """
        # 摄像头位置标识
        self.location = location
        # RTSP视频流地址
        self.rtsp_url = rtsp_url
        # 创建OpenCV视频捕获对象，连接到RTSP视频流
        self.cap = cv2.VideoCapture(rtsp_url)
        # 日志文件路径
        self.log_file_path = log_file_path
        # 图像保存的基础目录
        self.save_directory = save_directory
        # 最小帧哈希差异阈值（用于判断画面是否发生变化）
        self.min_frame_hash_diff = min_frame_hash_diff

        # 检查摄像头是否成功连接
        if not self.cap.isOpened():
            raise ValueError(f"Failed to open camera at {rtsp_url}")

            # 上一帧的哈希值对象（用于与当前帧比较）
        self.previous_frame_hash_object = ''
        # 上一帧保存的秒数（用于避免同一秒内重复保存）
        self.previous_frame_save_second = None


    @staticmethod
    def get_hash_object_of_frame(frame: np.ndarray) -> imagehash.ImageHash:
        """
        计算视频帧的感知哈希值

        感知哈希（Perceptual Hash）是一种用于比较图像相似度的算法，
        它将图像转换为一个固定长度的哈希值，相似图像的哈希值差异较小。

        参数:
            frame: OpenCV读取的BGR格式视频帧（numpy数组）

        返回:
            imagehash.ImageHash: 帧的感知哈希对象
        """
        # 将BGR彩色帧转换为灰度图（感知哈希通常在灰度图上计算）
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # 将numpy数组转换为PIL Image对象（imagehash库需要PIL Image格式）
        gray_frame = Image.fromarray(gray_frame)
        # 计算感知哈希值（phash：Perceptual Hash，基于离散余弦变换）
        frame_hash_value = imagehash.phash(gray_frame)
        # 将哈希值转换为ImageHash对象并返回
        return imagehash.hex_to_hash(str(frame_hash_value))


    def strat_saving(self):
        """
        开始监控并保存有变化的监控画面

        工作流程：
        1. 连接RTSP视频流
        2. 持续读取视频帧
        3. 计算当前帧与上一帧的哈希差异
        4. 如果差异超过阈值，保存当前帧
        5. 按时间层级（年/月/日/时/分/秒）组织存储目录
        6. 如果连接断开，自动重连

        注意：此方法会无限循环运行，直到程序被终止
        """
        # 外层循环：处理摄像头连接和重连
        while True:
            # 检查摄像头连接状态
            if self.cap.isOpened():
                # 尝试读取第一帧
                ret, frame = self.cap.read()
                if not ret:
                    # 读取失败，记录错误日志
                    with open(self.log_file_path, 'a') as f:
                        f.write(
                            f"{datetime.datetime.now()} Failed to read frame from camera {self.location}\n"
                        )
                    # 等待1秒后继续尝试
                    time.sleep(1)
                    continue
                # 计算第一帧的哈希值，作为后续比较的基准
                self.previous_frame_hash_object = self.get_hash_object_of_frame(frame)
            else:
                # 摄像头未连接，尝试重新连接
                self.cap = cv2.VideoCapture(self.rtsp_url)

            # 内层循环：持续读取和处理视频帧
            while self.cap.isOpened():
                # 读取当前帧
                ret, frame = self.cap.read()
                if not ret:
                    # 读取失败，记录错误日志并跳出内层循环（触发重连）
                    with open(self.log_file_path, 'a') as f:
                        f.write(
                            f"{datetime.datetime.now()} Failed to read frame from camera {self.location}\n"
                        )
                    break

                # 检查当前秒是否与上一帧保存的秒数相同
                # 如果相同，跳过处理（避免同一秒内重复保存）
                if datetime.datetime.now().second == self.previous_frame_save_second:
                    continue
                # 更新上一帧保存的秒数为当前秒
                self.previous_frame_save_second = datetime.datetime.now().second

                # 计算当前帧的哈希值
                current_frame_hash_object = self.get_hash_object_of_frame(frame)

                # 比较当前帧与上一帧的哈希差异
                # 差异值越大，表示画面变化越大
                if current_frame_hash_object - self.previous_frame_hash_object > self.min_frame_hash_diff:
                    # 画面变化超过阈值，更新上一帧哈希值为当前帧
                    self.previous_frame_hash_object = current_frame_hash_object

                    # 获取当前时间的年、月、日、时、分、秒
                    year, month, day = datetime.datetime.now().year, datetime.datetime.now().month, datetime.datetime.now().day
                    hour, minute, second = datetime.datetime.now().hour, datetime.datetime.now().minute, datetime.datetime.now().second

                    # 构建当前帧的保存目录路径（按时间层级组织）
                    # 目录结构：基础目录/位置/年/月/日/时/分/
                    current_frame_save_root = os.path.join(
                        self.save_directory,
                        self.location,
                        str(year), str(month), str(day),
                        str(hour), str(minute),
                    )
                    # 创建目录（如果不存在）
                    os.makedirs(current_frame_save_root, exist_ok=True)

                    # 构建当前帧的保存文件路径（文件名为秒数.jpg）
                    current_frame_save_path = os.path.join(
                        current_frame_save_root,
                        str(second) + '.jpg'
                    )
                    # 保存当前帧为JPEG图像
                    cv2.imwrite(current_frame_save_path, frame)

            # 内层循环结束，释放摄像头资源（准备重连）
            self.cap.release()
