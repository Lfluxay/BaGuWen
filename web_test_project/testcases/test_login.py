import pytest
from page.login_page import LoginPage
from page.index_page import IndexPage
from datas.login_data import LoginData



class TestLogin:
    @pytest.mark.parametrize('case', LoginData.login_pass_data)
    def test_login(self, case, login_fixture):
        driver = login_fixture
        # 1.登录操作
        # 创建登录页面对象
        l_page = LoginPage(driver)
        # 调用登录方法
        l_page.login(mobile=case['mobile'], pwd=case['pwd'])

        # 2.校验结果
        i_page = IndexPage(driver)
        res = i_page.get_user_info()
        assert res == case["expected"]



    @pytest.mark.parametrize("case", LoginData.login_error_data)
    def test_login_error(self, case, login_fixture):
        driver = login_fixture
        # 1.登录操作
        # 创建登录页面对象
        l_page = LoginPage(driver)
        # 调用登录方法
        l_page.login(mobile=case['mobile'], pwd=case['pwd'])

        # 2.验证结果并断言
        res = l_page.get_error_text()
        assert res == case["expected"]



    @pytest.mark.parametrize("case", LoginData.login_alert_data)
    def test_login_alert(self, case, login_fixture):
        driver = login_fixture
        # 1.登录操作
        # 创建登录页面对象
        l_page = LoginPage(driver)
        # 调用登录方法
        l_page.login(mobile=case['mobile'], pwd=case['pwd'])

        # 2.验证结果并断言
        res = l_page.get_alert_text()
        assert res == case["expected"]