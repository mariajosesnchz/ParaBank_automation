from pages.base_page import BasePage
from locators.login_locators import LoginLocators
from utils.config import BASE_URL


class LoginPage(BasePage):

    def open(self):
        self.driver.get(BASE_URL) 

    def open_login(self):
        self.driver.get(BASE_URL)    

    def enter_username(self, username):
        self.type(LoginLocators.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.type(LoginLocators.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(LoginLocators.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def go_to_register(self):
        self.click(LoginLocators.REGISTER_LINK)

    def logout(self):
        self.click(LoginLocators.LOGOUT_LINK)

    def is_logged(self):
        return self.is_visible(LoginLocators.LOGOUT_LINK)

    def get_page_title(self):
        return self.get_text(LoginLocators.WELCOME_MESSAGE)
    
    def get_error_message(self):
        return self.get_text(LoginLocators.ERROR_MESSAGE)
    
    def is_error_displayed(self):
        return self.is_visible(LoginLocators.ERROR_MESSAGE)
   
    def login_registered_user(self, user):

     self.enter_username(user["username"])

     self.enter_password(user["password"])

     self.click_login()