from pages.base_page import BasePage
from locators.account_locators import AccountLocators
from selenium.webdriver.support.ui import Select
from utils import session_data

class AccountPage(BasePage):


    def open_new_account(self):

        self.click(
            AccountLocators.OPEN_ACCOUNT_LINK
        )


    def select_account_type(self, account_type):

        dropdown = self.driver.find_element(
            *AccountLocators.ACCOUNT_TYPE_SELECT
        )

        select = Select(dropdown)

        select.select_by_visible_text(
            account_type
        )


    def select_existing_account(self):

      dropdown = self.driver.find_element(
        *AccountLocators.FROM_ACCOUNT_SELECT
    )

      select = Select(dropdown)

      print("Cantidad de opciones:", len(select.options))

      for option in select.options:
        print(
            "texto:", option.text,
            "valor:", option.get_attribute("value")
        )



    def click_open_account(self):

        self.click(
            AccountLocators.OPEN_ACCOUNT_BUTTON
        )


    def create_new_account(self, account_type):

      self.open_new_account()

      self.select_account_type(account_type)

      self.select_existing_account()
 
      self.click_open_account()

    # guardar el número de cuenta recién creada
      self.new_account = self.get_new_account_number()



    def is_account_created(self):

        return self.is_visible(
            AccountLocators.SUCCESS_MESSAGE
        )


    def get_new_account_number(self):

        return self.get_text(
            AccountLocators.NEW_ACCOUNT_NUMBER
        )
    
    def open_transfer_funds(self):

        self.click(
           AccountLocators.TRANSFER_FUNDS_LINK
    )
            

    def enter_amount(self, amount):

        self.type(
           AccountLocators.AMOUNT_INPUT,
           amount
    )

    def select_from_account(self):

        dropdown = Select(
           self.driver.find_element(
            *AccountLocators.FROM_ACCOUNT_TRANSFER
        )
    )

        dropdown.options[0].click()


    def select_to_account(self):

      dropdown = Select(
        self.driver.find_element(
            *AccountLocators.TO_ACCOUNT_TRANSFER
        )
    )

      dropdown.select_by_visible_text(
        self.new_account
    )


    def click_transfer(self):

       self.click(
         AccountLocators.TRANSFER_BUTTON
    )
       
    def transfer_money(self, amount):

      self.open_transfer_funds()

      self.enter_amount(amount)

      self.select_from_account()

      self.select_to_account()

      self.click_transfer()    


    def is_transfer_completed(self):

       return self.is_visible(
        AccountLocators.TRANSFER_SUCCESS
    )


   
       
   
   

    