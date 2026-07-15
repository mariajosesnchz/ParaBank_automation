from pytest_bdd import scenarios, given, when, then

from utils import session_data
from utils.data_generator import DataGenerator

scenarios("../features/register_login.feature")
@given("el usuario se encuentra en la pagina de inicio de ParaBank")
def open_login(login_page):

    login_page.open()

@when("el usuario navega hacia la pagina de registro")
def go_register(login_page):

    login_page.go_to_register()    



@when("completa el formulario con informacion valida")
def fill_form(register_page):

    user = DataGenerator.generate_user()

    session_data.REGISTERED_USER = user

    register_page.fill_form(user)

@when('hace clic en el boton "Register"')
def click_register(register_page):

    register_page.click_register()    

@when("el usuario cierra sesion")
def logout(login_page):

    login_page.logout()    

@when("inicia sesion con el usuario registrado")
def login(login_page):

    login_page.login_registered_user(
        session_data.REGISTERED_USER
    )

@then("el sistema muestra la pagina principal de la cuenta")
def validate(login_page):

    assert login_page.is_logged()

@then('el usuario visualiza la pagina "Accounts Overview"')
def validate_page(login_page):

    assert login_page.get_page_title() == "Accounts Overview"            