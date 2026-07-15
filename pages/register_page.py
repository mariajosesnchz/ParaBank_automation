from pages.base_page import BasePage
from locators.register_locators import RegisterLocators


class RegisterPage(BasePage):

    def open_register(self):
        self.click(RegisterLocators.REGISTER_LINK)

    def fill_form(self, user):

        self.type(RegisterLocators.FIRST_NAME, user["first_name"])

        self.type(RegisterLocators.LAST_NAME, user["last_name"])

        self.type(RegisterLocators.ADDRESS, user["address"])

        self.type(RegisterLocators.CITY, user["city"])

        self.type(RegisterLocators.STATE, user["state"])

        self.type(RegisterLocators.ZIP_CODE, user["zip_code"])

        self.type(RegisterLocators.PHONE, user["phone"])

        self.type(RegisterLocators.SSN, user["ssn"])

        self.type(RegisterLocators.USERNAME, user["username"])

        self.type(RegisterLocators.PASSWORD, user["password"])

        self.type(RegisterLocators.CONFIRM_PASSWORD, user["password"])

    def click_register(self):
        self.click(RegisterLocators.REGISTER_BUTTON)

    def is_registered(self):
        return self.is_visible(RegisterLocators.SUCCESS_MESSAGE)