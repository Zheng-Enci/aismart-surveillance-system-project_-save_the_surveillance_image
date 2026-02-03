```markdown c:\Users\zheng\Desktop\BaiduSyncdisk\ZhengEnCi\AiWorkShop\AISmartSurveillanceSystemProject\Save_the_surveillance_image\README.md
# AI智能监控系统

## 📖 项目简介

AI智能监控系统是一个基于Python开发的实时视频监控解决方案，专门用于海康威视网络摄像头的智能监控和画面保存。系统通过RTSP协议连接摄像头，使用感知哈希算法实时检测画面变化，仅保存发生变化的监控画面，有效节省存储空间。

### 核心功能

- 🎥 **多摄像头并发监控**：支持同时连接多个海康威视网络摄像头
- 🧠 **智能画面检测**：基于感知哈希算法自动检测画面变化
- 💾 **智能存储管理**：仅保存发生变化的监控画面，大幅节省存储空间
- 📁 **时间层级存储**：按年/月/日/时/分/秒组织存储目录结构
- 🔄 **自动重连机制**：摄像头连接断开后自动重连，确保监控不中断
- 📊 **多线程处理**：每个摄像头独立线程运行，互不干扰
- 📝 **日志记录**：详细记录运行状态和错误信息，便于问题排查
- 🧹 **自动图像清理**：当磁盘空间不足时，自动删除最旧的监控图像，确保系统稳定运行

## 🚀 快速开始

### 环境要求

- **Python版本**：3.13 或更高版本
- **操作系统**：Windows / Linux / macOS
- **网络环境**：能够访问摄像头RTSP视频流

### 安装步骤

1. **克隆或下载项目**
   ```bash
   git clone https://gitee.com/zheng-enci050704/aismart-surveillance-system-project_-save_the_surveillance_image.git
   cd Save_the_surveillance_image
   ```

2. **安装依赖包**
   
   方法一：使用安装脚本
   ```bash
   python install_dependencies.py
   ```
   
   方法二：使用requirements.txt
   ```bash
   pip install -r requirements.txt
   ```
   
   项目依赖包包括：
   - `colorama==0.4.6` - 彩色输出支持
   - `ImageHash==4.3.2` - 图像哈希库，用于计算帧之间的相似度
   - `numpy==2.2.6` - 数值计算库
   - `opencv-python==4.12.0.88` - OpenCV库，用于视频流处理和图像操作
   - `pillow==12.1.0` - PIL图像处理库
   - `PyWavelets==1.9.0` - 小波变换库
   - `scipy==1.17.0` - 科学计算库
   - `tqdm==4.67.1` - 进度条库，用于显示安装进度

3. **配置摄像头**
   
   编辑 `config.py` 文件，配置您的摄像头信息：
   ```python
   self.camera_url_and_location = [
       ["rtsp://用户名:密码@IP地址:端口/路径", '位置标识', 阈值],
       # 添加更多摄像头配置...
   ]
   ```

4. **运行程序**
   ```bash
   python main.py
   ```

## ⚙️ 配置说明

### 磁盘空间配置

在 `config.py` 中配置磁盘空间相关参数：

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `min_disk_free_space` | 磁盘最小剩余空间阈值（字节） | 50GB（50 * 1024 * 1024 * 1024） |
| `check_disk_free_space_interval_seconds` | 磁盘空间检查时间间隔（秒） | 60秒（1分钟） |

### 摄像头配置

在 `config.py` 中配置摄像头信息，每个摄像头需要提供三个参数：

| 参数 | 说明 | 示例 |
|------|------|------|
| RTSP地址 | 摄像头的RTSP视频流地址 | `rtsp://admin:password@192.168.1.100:554/Streaming/Channels/101` |
| 位置标识 | 摄像头的位置名称，用于区分不同摄像头 | `Hall`、`Inside_106`、`Outside_104` |
| 哈希阈值 | 画面变化检测阈值，值越小越敏感 | `1`（最敏感）、`2`（较敏感） |

### RTSP地址格式

海康威视摄像头的RTSP地址通常格式为：
```
rtsp://用户名:密码@IP地址:端口/Streaming/Channels/码流通道
```

- **码流通道**：`101` 为主码流，`102` 为子码流

### 哈希阈值说明

- **阈值 = 1**：最敏感，微小的画面变化也会触发保存
- **阈值 = 2**：较敏感，需要明显的画面变化才会触发保存
- **阈值 = 3+**：较不敏感，只有较大的画面变化才会触发保存

建议根据实际场景调整：
- 室内场景：建议使用 1-2
- 室外场景：建议使用 2-3（避免风吹草动触发保存）

## 📂 项目结构

```
Save_the_surveillance_image/
├── main.py                                    # 主程序入口
├── config.py                                  # 配置管理模块
├── install_dependencies.py                    # 依赖安装脚本
├── README.md                                  # 项目说明文档
├── models/                                    # 模型目录
│   └── cameras/                               # 摄像头模型
│       └── hikvision_ds_2de3q140my_t_glse_4mm_camera.py  # 海康威视摄像头监控类
├── utils/                                     # 工具类目录
│   ├── image_cleaner.py                       # 图像自动清理工具类
│   ├── image_utils.py                         # 图像工具类
│   ├── disk_utils.py                          # 磁盘操作工具类
│   └── Disk.py                                # 磁盘空间查询工具类
├── static/                                    # 静态文件目录（自动创建）
│   └── images/                               # 保存的监控图像
│       ├── Hall/                              # 大厅摄像头图像
│       │   └── 2026/2/2/14/30/               # 时间层级目录
│       │       └── 15.jpg                    # 保存的图像文件
│       ├── Inside_106/                        # 106室内摄像头图像
│       └── Outside_104/                       # 104室外摄像头图像
├── logs/                                      # 日志目录（自动创建）
│   ├── Hall.log                               # 大厅摄像头日志
│   ├── Inside_106.log                         # 106室内摄像头日志
│   └── Outside_104.log                        # 104室外摄像头日志
└── Note/                                      # 笔记目录
    └── UpdateLogs/                            # 更新日志
        └── 2026/2/2/                          # 按日期组织的更新日志
            └── 02.md                          # 更新日志文件
        └── 2026/2/3/                          # 按日期组织的更新日志
            └── 03.md                          # 更新日志文件
```

## 🔧 技术实现

### 感知哈希算法

系统使用感知哈希（Perceptual Hash）算法来检测画面变化：

1. **灰度转换**：将BGR彩色帧转换为灰度图
2. **哈希计算**：使用离散余弦变换（DCT）计算感知哈希值
3. **差异比较**：计算当前帧与上一帧的哈希差异
4. **阈值判断**：如果差异超过阈值，认为画面发生变化

### 工作流程

```
1. 初始化配置
   ↓
2. 遍历摄像头配置
   ↓
3. 为每个摄像头创建独立线程
   ↓
4. 连接RTSP视频流
   ↓
5. 读取视频帧
   ↓
6. 计算帧哈希值
   ↓
7. 比较与上一帧的差异
   ↓
8. 差异超过阈值？
   ├─ 是 → 保存当前帧
   └─ 否 → 继续读取下一帧
   ↓
9. 连接断开？
   ├─ 是 → 自动重连
   └─ 否 → 继续监控
```

## 📊 使用示例

### 基本使用

```python
from config import Config
from models.cameras.hikvision_ds_2de3q140my_t_glse_4mm_camera import HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera

# 初始化配置
config = Config()

# 创建摄像头监控对象
camera = HikvisionDS2DE3Q140MYTGLSE4mmNetworkCamera(
    rtsp_url="rtsp://admin:password@192.168.1.100:554/Streaming/Channels/101",
    location="TestCamera",
    save_directory="./static/images",
    log_file_path="./logs/TestCamera.log",
    min_frame_hash_diff=2
)

# 开始监控
camera.strat_saving()
```

## 📝 更新日志

详细的更新日志请查看 [Note/UpdateLogs/](Note/UpdateLogs/) 目录。

### 最新更新

- **2026年2月3日**：v1.1.0 - 实现图像自动清理功能，添加requirements.txt依赖管理
- **2026年2月2日**：v1.0.0 - 添加高质量代码注释，提升代码可读性和可维护性

## ⚠️ 注意事项

1. **网络稳定性**：确保网络连接稳定，避免频繁断开重连
2. **存储空间**：根据监控时长和画面变化频率，预留足够的存储空间
3. **密码安全**：RTSP地址中包含密码，请妥善保管配置文件
4. **性能优化**：建议每个摄像头独立线程运行，避免资源竞争
5. **日志管理**：定期清理日志文件，避免占用过多磁盘空间

## 🐛 常见问题

### Q1: 摄像头连接失败怎么办？

**A:** 请检查以下几点：
- 确认RTSP地址格式正确
- 确认用户名和密码正确
- 确认网络连接正常
- 确认摄像头支持RTSP协议

### Q2: 保存的图像太多怎么办？

**A:** 可以调整以下参数：
- 增加 `min_frame_hash_diff` 阈值，降低敏感度
- 减少监控摄像头数量
- 定期清理旧的监控图像

### Q3: 如何查看运行日志？

**A:** 日志文件保存在 `logs/` 目录下，每个摄像头对应一个日志文件：
```
logs/
├── Hall.log
├── Inside_106.log
└── Outside_104.log
```

## 📄 许可证

本项目仅供学习和研究使用。

## 👥 贡献

欢迎提交Issue和Pull Request来改进本项目。

## 📧 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 发送邮件

---

**最后更新**：2026年2月3日
```