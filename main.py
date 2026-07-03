import pytest
import os
import shutil
from base_tools.my_logger import logger

# 定义报告路径
JSON_REPORT_DIR = "./report/json"
HTML_REPORT_DIR = "./report/html"

if __name__ == '__main__':
    logger.info("开始执行UI测试用例")

    # 运行前清空旧json报告（解决你需求：每次运行删除旧json）
    if os.path.exists(JSON_REPORT_DIR):
        shutil.rmtree(JSON_REPORT_DIR)
        print(f"已删除旧报告目录：{JSON_REPORT_DIR}")

    pytest.main()

    logger.info("用例执行完成，准备生成测试报告")

    # 生成html报告，--clean 清空旧html
    os.system(f"allure generate {JSON_REPORT_DIR} -o {HTML_REPORT_DIR} --clean")

    logger.info("测试报告生成成功!")

    # 打开报告
    os.system(f"allure open {HTML_REPORT_DIR}")