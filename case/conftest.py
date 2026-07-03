import allure
from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext
import pytest
from base_tools.my_logger import logger

# 在pytest测试框架中,@pytest.hookimpl(hookwrapper=True)表示一个装饰器，
# 这是一个钩子函数的包装器，允许在测试运行的不同阶段插入自定义逻辑。
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """用例运行有三个阶段(when)
        setup: 前置处理阶段
        call: 执行测试阶段
        teardown: 后置处理阶段
    """
    # 获取钩子方法的调用结果
    outcome = yield
    # 获取测试报告对象
    report = outcome.get_result()
    # 判断用例执行阶段，失败时添加截图和文件
    if report.when == "call" and report.failed:
        # 从测试用例中提取page对象
        if "page" in item.funcargs:
            page = item.funcargs.get("page")
            # test_name = item.name
            # 添加失败截图
            screenshot_path = r"result/{}.png".format(item.name)
            # 保存截图
            page.screenshot(path=screenshot_path)
            # 添加到测试报告
            allure.attach.file(
                screenshot_path,
                "失败截图",
                allure.attachment_type.PNG
            )
            # 保存追踪文件
            tracing_path = r"result/{}.zip".format(item.name)
            page.context.tracing.stop(path=tracing_path)
            # 为下一条测试用例重新开始追踪
            page.context.tracing.start()
            # 添加到测试报告
            allure.attach.file(
                tracing_path,
                "失败追踪文件",
                allure.attachment_type.ZIP
            )



# session 全局playwright实例
@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        logger.info("实例化playwright")
        yield p

# session 全局浏览器，所有用例共享一个浏览器进程
@pytest.fixture(scope="session")
def browser_instance(playwright_instance) -> Browser:
    browser = playwright_instance.chromium.launch(headless=False)  # 可选：headless=False 显示浏览器界面
    logger.info("实例化浏览器对象")
    yield browser

# 定义session级别的额page实例
@pytest.fixture(scope="session")
def page(browser_instance) -> Page:
    logger.info("实例化context")
    context = browser_instance.new_context()
    # 创建page实例
    page = context.new_page()
    # 开启追踪
    logger.info("实例化page对象")
    context.tracing.start()
    yield page
    page.close()
    context.close()
    # 会话结束统一关闭浏览器
    browser_instance.close()
