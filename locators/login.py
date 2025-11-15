from selenium.webdriver.common.by import By

class LoginLocators:
    usernameInput = (By.ID, 'user-name')
    passwordInput = (By.ID, 'password')
    loginButton = (By.ID, 'login-button')
    errorMessage = (By.NAME, 'login-button')
    successLogin = (By.XPATH, "//span[text()='Products']")
    closeErrorMsg = (By.CLASS_NAME, 'error-button')