from selenium.webdriver.remote.webdriver import WebDriver


class IndexPage:
    def __init__(self, driver:WebDriver):
        self.driver = driver

    def get_user_info(self):
        try:
            self.driver.find_element_by_xpath('(//a[contains(text(),"我的")])[1]')
        except:
            res = "登录失败"
        else:
            res = "登录成功"
        return res