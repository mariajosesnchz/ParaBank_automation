from selenium.webdriver.common.by import By


class AccountLocators:

    # Link del menú principal
    OPEN_ACCOUNT_LINK = (
        By.LINK_TEXT,
        "Open New Account"
    )


    # Tipo de cuenta
    ACCOUNT_TYPE_SELECT = (
        By.ID,
        "type"
    )


    # Cuenta origen para abrir una nueva cuenta
    FROM_ACCOUNT_SELECT = (
        By.ID,
        "fromAccountId"
    )


    # Botón abrir cuenta
    OPEN_ACCOUNT_BUTTON = (
        By.CSS_SELECTOR,
        "input[value='Open New Account']"
    )


    # Mensaje de cuenta creada
    SUCCESS_MESSAGE = (
        By.XPATH,
        "//h1[contains(text(),'Account Opened')]"
    )


    # Número de cuenta nueva
    NEW_ACCOUNT_NUMBER = (
        By.ID,
        "newAccountId"
    )


    # Menú Transfer Funds
    TRANSFER_FUNDS_LINK = (
        By.LINK_TEXT,
        "Transfer Funds"
    )

    # Monto
    AMOUNT_INPUT = (
        By.ID,
        "amount"
    )

    # # Cuenta origen de la transferencia
    FROM_ACCOUNT_TRANSFER = (
        By.ID,
        "fromAccountId"
    )

    # Cuenta destino
    TO_ACCOUNT_TRANSFER = (
        By.ID,
       "toAccountId"
    )

    # Botón Transfer
    TRANSFER_BUTTON = (
        By.CSS_SELECTOR,
       "input[value='Transfer']"
    )

    # Mensaje de éxito
    TRANSFER_SUCCESS = (
       By.XPATH,
      "//h1[contains(text(),'Transfer Complete!')]"
    )
    

    