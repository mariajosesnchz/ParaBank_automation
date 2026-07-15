import pytest

from utils.driver_factory import DriverFactory

from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.account_page import AccountPage

from utils.data_generator import DataGenerator
from utils import session_data

@pytest.fixture(scope="function")
def driver():

    driver = DriverFactory.get_driver()

    yield driver

    driver.quit()


@pytest.fixture
def login_page(driver):

    return LoginPage(driver)


@pytest.fixture
def register_page(driver):
    return RegisterPage(driver)

@pytest.fixture
def account_page(driver):

    return AccountPage(driver)

@pytest.fixture
def authenticated_user(driver):

    login_page = LoginPage(driver)
    register_page = RegisterPage(driver)

    login_page.open()
    login_page.go_to_register()

    user = DataGenerator.generate_user()
    session_data.REGISTERED_USER = user

    register_page.fill_form(user)
    register_page.click_register()

    # Ya quedó autenticado
    return user








