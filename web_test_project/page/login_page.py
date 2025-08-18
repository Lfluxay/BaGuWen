"""
页面元素定位的优化：
    1.将所有操作元素的定位方式，保存为页面的类属性

    2.单独抽取一个定位的模块

"""

from locator.login_locator import LoginLocator as loc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver

# """登录页面"""
# # 方法1
# class LoginPage:
#
#     mobile_loc = (By.XPATH, "//input[@name='phone']")
#     pwd_loc = (By.XPATH, "//input[@name='password']")
#     login_btn_loc = (By.XPATH, "//button[@class='btn btn-special']")
#     page_error_info_loc = (By.XPATH, '//div[@class="form-error-info"]')
#     page_alert_info_loc = (By.XPATH, "//div[@class='layui-layer-content']")
#
#     def __init__(self, driver: WebDriver):
#         self.driver = driver
#
#     def login(self, mobile, pwd):
#         """登录操作"""
#         # 1.输入账号
#         self.driver.find_element(*self.mobile_loc).send_keys(mobile)
#         # 2.输入密码
#         self.driver.find_element(*self.pwd_loc).send_keys(pwd)
#         # 3.点击登录
#         self.driver.find_element(*self.login_btn_loc).click()
#
#
#     def get_error_text(self):
#         """获取页面错误提示"""
#         res = self.driver.find_element(*self.page_error_info_loc).text
#         return res
#
#     def get_alert_text(self):
#         """获取弹出窗口的错误提示"""
#         ele = WebDriverWait(self.driver, 5, 0.2).until(
#             EC.visibility_of_element_located(self.page_alert_info_loc)
#         )
#         res = ele.text
#         return res



"""登录页面"""
# 方案2
class LoginPage:

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def login(self, mobile, pwd):
        """登录操作"""
        # 1.输入账号
        self.driver.find_element(*loc.mobile_loc).send_keys(mobile)
        # 2.输入密码
        self.driver.find_element(*loc.pwd_loc).send_keys(pwd)
        # 3.点击登录
        self.driver.find_element(*loc.login_btn_loc).click()


    def get_error_text(self):
        """获取页面错误提示"""
        res = self.driver.find_element(*loc.page_error_info_loc).text
        return res

    def get_alert_text(self):
        """获取弹出窗口的错误提示"""
        ele = WebDriverWait(self.driver, 5, 0.2).until(
            EC.visibility_of_element_located(loc.page_alert_info_loc)
        )
        res = ele.text
        return res