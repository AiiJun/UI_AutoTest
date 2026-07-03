from playwright.sync_api import Page, expect
"""导入的Page，会在pytest测试框架执行时自动实例化的一个页面对象"""
import pytest
from pages.login_page import LoginPage
import allure
from base_tools.read_yaml import my_read_yaml
from base_tools.my_logger import logger

test_datas = my_read_yaml(r"./caseData/login_data.yaml")
@allure.title("{title}")
@allure.epic("登录与注册")
@allure.feature("登录模块")
@pytest.mark.parametrize("title, case",[(data.get('title'), data) for data in test_datas])
def test_login(page: Page, case, title):
    logger.info("开始执行测试用例：{},数据：{}".format(title, case))
    login_page = LoginPage(page)
    # 直接调用进入首页的方法
    login_page.get_index()
    # 直接调用登录操作封装方法
    login_page.my_login(**case.get("data"))
    # assert login_page.get_login_info() == case.get("except_msg")
    page.wait_for_timeout(500)
    if login_page.form_info.is_visible():
        expect(login_page.form_info).to_contain_text(case.get("except_msg"))
    else:
        expect(login_page.user_info).to_contain_text(case.get("except_msg"))