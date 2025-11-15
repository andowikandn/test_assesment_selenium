from locators.login import LoginLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class LoginPages:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def input_username(self, username: str):
        with allure.step('Input username'):
            self.wait.until(
                EC.presence_of_element_located(LoginLocators.usernameInput)
            ).send_keys(username)

    def input_password(self, password: str):
        with allure.step('Input password'):
            self.wait.until(
                EC.presence_of_element_located((LoginLocators.passwordInput))
            ).send_keys(password)

    
    def tap_login(self):
        with allure.step('Click login button'):
            self.wait.until(
                EC.element_to_be_clickable((LoginLocators.loginButton))
            ).click()

    def verify_LoginSuccess(self):
        with allure.step('Verify login success'):
            assert self.wait.until(
                EC.visibility_of_element_located((LoginLocators.successLogin))
            ).is_displayed()

    def verify_ErrorMessage(self):
        with allure.step('Verify error message login failed'):
            assert self.wait.until(
                EC.visibility_of_element_located(LoginLocators.errorMessage)
            ).is_displayed()

    def close_errorMsg(self):
        with allure.step('Close error message'):
            self.wait.until(
                EC.element_to_be_clickable((LoginLocators.closeErrorMsg))
            ).click()