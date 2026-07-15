Feature: Registro e inicio de sesion

  Como nuevo cliente

  Quiero registrarme e iniciar sesion

  Para acceder a mi cuenta bancaria

  Background:

    Given el usuario se encuentra en la pagina de inicio de ParaBank

  @e2e

  Scenario: Registro e inicio de sesion exitoso

    When el usuario navega hacia la pagina de registro

    And completa el formulario con informacion valida

    And hace clic en el boton "Register"

    And el usuario cierra sesion

    And inicia sesion con el usuario registrado

    Then el sistema muestra la pagina principal de la cuenta

    And el usuario visualiza la pagina "Accounts Overview"