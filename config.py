import os


class Config:
    def __init__(self) -> None:
        self.project_root_directory_path = os.path.dirname(os.path.abspath(__file__))
        self.camera_url_and_location = [
            ["rtsp://admin:AIfang0705@10.0.48.246:554/Streaming/Channels/101", 'Hall', 1],
            ['rtsp://admin:AIfang0705@10.0.48.249:554/Streaming/Channels/101', 'Inside_106', 2],
            ['rtsp://admin:AIfang0705@10.0.48.247:554/Streaming/Channels/101', 'Outside_104', 2]
        ]

