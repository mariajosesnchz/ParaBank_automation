from pytest_bdd import scenarios, given, then, when

from utils import session_data



scenarios("../features/transfer.feature")
@given("el usuario se encuentra autenticado en ParaBank")

def user_authenticated(authenticated_user):
    return authenticated_user



@given("el usuario tiene al menos dos cuentas bancarias")

def create_second_account(account_page):

    session_data.NEW_ACCOUNT = account_page.create_new_account(
        "CHECKING"
    )


@then("la nueva cuenta debe crearse correctamente")
def validate_account(account_page):

    assert account_page.is_account_created()


@when('el usuario transfiere "50" dolares a la nueva cuenta')
def transfer_money(account_page):

    account_page.transfer_money("50")    

@then("la transferencia se realiza correctamente")
def validate_transfer(account_page):

    assert account_page.is_transfer_completed()