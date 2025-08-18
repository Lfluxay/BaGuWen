from selenium.webdriver.common.by import By


class LoginLocator:
    mobile_loc = (By.XPATH, "//input[@name='phone']")
    pwd_loc = (By.XPATH, "//input[@name='password']")
    login_btn_loc = (By.XPATH, "//button[@class='btn btn-special']")
    page_error_info_loc = (By.XPATH, '//div[@class="form-error-info"]')
    page_alert_info_loc = (By.XPATH, "//div[@class='layui-layer-content']")
