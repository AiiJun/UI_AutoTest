from playwright.sync_api import Page
import allure
from base_tools.my_logger import logger

# 定义一个page类
class LoginPage():

    def __init__(self, page: Page):
        # 实例化page对象的方法
        self.page = page
        # 元素定位
        self.login_button = self.page.get_by_role("button", name="登录") # 登录界面
        self.user_input = self.page.get_by_role("textbox", name="用户名或邮箱") # 用户名
        self.pwd_input = self.page.get_by_role("textbox", name="密码") # 用户密码
        self.login_request = self.page.locator("form").get_by_role("button", name="登录") # 请求登录
        # 断言
        self.form_info = self.page.locator("form") # 登录弹窗
        self.user_info = self.page.get_by_label("会话下拉菜单开关").get_by_text("张三") # 登录用户信息

    def get_index(self):
        logger.info("打开首页，地址：https://www.wangdanatest.top/")
        try:
            self.page.goto("https://www.wangdanatest.top/")
        except:
            logger.error("页面打开失败")
            raise "页面打开失败"

    def my_login(self, user_name, pwd):
        """登录操作封装"""
        # 点击-登录
        with allure.step("点击-登录"):
            self.login_button.click()
        # 输入用户名
        with allure.step("输入用户名"):
            if user_name:
                self.user_input.fill(str(user_name))
        # 输入密码
        with allure.step("输入密码"):
            if pwd:
                self.pwd_input.fill(str(pwd))
        # 点击-提交
        with allure.step("点击-提交登录"):
            self.login_request.click()

    # def get_login_info(self):
    #     """封装获取断言的方法"""
    #     # self.page.wait_for_timeout(500)
    #     # if self.page.get_by_text("登录信息有误").count() > 0:
    #     #     self.form_info.inner_text()
    #     # else:
    #     #     self.user_info.inner_text()
            
    #     # 去掉硬等待，改用try-except等待元素更稳定
    #     error_tip = self.page.get_by_text("登录信息有误")
    #     try:
    #         # 等待错误提示出现
    #         error_tip.wait_for(timeout=2000)
    #         text = error_tip.inner_text()
    #         return text.strip() if text else ""
    #     except Exception:
    #         # 无错误提示，取登录后用户名
    #         # 这里 self.user_info 必须是干净的Locator，不能带to_contain_text
    #         self.user_info.wait_for(timeout=3000)
    #         text = self.user_info.inner_text()
    #         return text.strip() if text else ""