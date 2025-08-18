class LoginData:
    login_pass_data = [
        {"mobile": '18684720553', "pwd": 'python', "expected": '登录成功'}
    ]

    login_error_data = [
        {"mobile": '', "pwd": 'pyt1234', "expected": '请输入手机号'},
        {"mobile": '1868472055a', "pwd": 'pyt1234', "expected": '请输入正确的手机号'},
        {"mobile": '1868472055', "pwd": 'pyt1234', "expected": '请输入正确的手机号'},
        {"mobile": '186847205577', "pwd": 'pyt1234', "expected": '请输入正确的手机号'},
        {"mobile": '18684720553', "pwd": '', "expected": '请输入密码'}
    ]

    login_alert_data = [
        {"mobile": '18684720553', "pwd": 'pyt1234', "expected": '帐号或密码错误!'},
        {"mobile": '18900009999', "pwd": 'pyt1234', "expected": '此账号没有经过授权，请联系管理员!'}
    ]