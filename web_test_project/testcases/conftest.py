import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def login_fixture():
    # 1.前置操作
    driver = webdriver.Chrome()
    driver.get("http://8.129.91.152:8765/Index/login.html")
    driver.implicitly_wait(5)
    # 2.后置操作
    yield driver
    driver.quit()