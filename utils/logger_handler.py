import logging
from datetime import datetime
from utils.path_tools import get_abs_path
import os

#日志保存的根目录
LOG_ROOT = get_abs_path("logs")
#确保日志的目录存在
os.makedirs(LOG_ROOT, exist_ok=True)

#确保日志的格式配置
DEFAULT_LOG_FORMAT = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
)  #日志输出时间，名字，日志级别（error、info、debug），文件名：哪一行，正文信息

#日志器（Logger）负责产生日志，Handler 负责决定把日志打印到控制台、写入文件、发送到网络 / 数据库等，一个 Logger 可以绑定多个 Handler，实现日志多端输出
#在日志系统中，Handler（处理器 / 句柄） 是负责接收日志记录并将其输出到指定目标的核心组件，是日志从生成到落地的 “执行者”。
def get_logger(
        name: str = "agent", #日志名称
        console_level: int = logging.INFO,     #设置默认级别
        file_level: int = logging.DEBUG,       #文件级别
        log_file = None,
) -> logging.Logger:
    logger = logging.getLogger(name)  #创建日志
    logger.setLevel(logging.DEBUG)

    #避免重复添加Handler
    if logger.handlers:
        return logger

    #控制台Handler
    console_handler = logging.StreamHandler() #StreamHandler：输出到控制台（默认）,FileHandler：写入本地文件,RotatingFileHandler：按文件大小分割的文件处理器（防止日志文件过大）
    console_handler.setLevel(console_level)   #设置级别
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)  #设置日志格式

    logger.addHandler(console_handler)

    #文件Handler
    if not log_file:  #日志文件的存放路径
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y%m%d')}.log")

    file_handler = logging.FileHandler(log_file,encoding="utf-8")
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(file_handler)

    return logger

#快捷获取日志管理器
logger = get_logger()

if __name__ == "__main__":
    logger.info("信息日志")
    logger.error("错误日志")
    logger.warning("警告日志")
    logger.debug("调试日志")
    #按级别大小输出，logger构建的控制台日志为INFO，控制台会只输出比INFO级别大的
