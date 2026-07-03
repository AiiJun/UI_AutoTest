import yaml
from base_tools.my_logger import logger

def my_read_yaml(file_name):
    logger.info("读取测试文件：{}".format(file_name))
    try:
        with open(file_name, 'r', encoding='utf-8') as f:
            value = yaml.safe_load(f)
        # print(f"读取到的yaml数据为：{value}")
        return value
    except:
        logger.error("文件读取失败")
        raise "读取失败，文件名：{}".format(file_name)
