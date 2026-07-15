from selenium.webdriver.common.by import By


class LoginLocators:

    USERNAME_INPUT = (By.NAME, "username")

    PASSWORD_INPUT = (By.NAME, "password")

    LOGIN_BUTTON = (By.CSS_SELECTOR, "input[value='Log In']")

    REGISTER_LINK = (By.LINK_TEXT, "Register")

    LOGOUT_LINK = (By.LINK_TEXT, "Log Out")

    WELCOME_MESSAGE = (By.CLASS_NAME, "title")

    ERROR_MESSAGE = (By.CLASS_NAME, "error")