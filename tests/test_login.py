from pages.login import LoginPages
import pytest
import allure

invalid_credentials = [
    ('wrongusername','secret_sauce'),
    ('standard_user','wrongpassword')
]

allure.feature('Login Failed')
@pytest.mark.parametrize('username,password', invalid_credentials)
def test_login_failed(username,password,browser):
    login = LoginPages(browser)
    login.input_username(username)
    login.input_password(password)
    login.tap_login()
    login.verify_ErrorMessage()
    login.close_errorMsg()

allure.feature('Login Success')
def test_login_success(browser):
    login = LoginPages(browser)
    login.input_username('standard_user')
    login.input_password('secret_sauce')
    login.tap_login()
    login.verify_LoginSuccess()