import logging
import os
import time

# 封装一个日志类
class logger():
    def __init__(self):
        # 初始化记录器
        self.logger = logging.getLogger()
        # 设置记录器的日志等级
        self.logger.setLevel(logging.DEBUG)

        # 控制台输出处理器
        sh = logging.StreamHandler()
        # 设置日志等级
        sh.setLevel(logging.DEBUG)

        # 处理日志文件路径
        file_name = r"{}.log".format(time.strftime("%Y-%m-%d"))
        file_path = os.path.join(os.path.dirname(__file__), "..", "log")
        if not os.path.isdir(file_path):
            os.makedirs(file_path)
        # 日志文件输出处理器
        fh = logging.FileHandler(filename=os.path.join(file_path, file_name), encoding="utf-8")
        # 设置日志等级
        fh.setLevel(logging.INFO)

        # 定义日志输出格式
        formater = logging.Formatter("%(asctime)s|%(levelname)s|%(filename)s|%(lineno)s|%(message)s")

        # 设置处理器日志输出格式
        fh.setFormatter(formater)
        sh.setFormatter(formater)

        # 将处理器添加到记录器中
        self.logger.addHandler(fh)
        self.logger.addHandler(sh)

logger = logger().logger