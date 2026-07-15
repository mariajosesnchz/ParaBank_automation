Feature: Transferencia entre cuentas

  Como cliente autenticado
  Quiero transferir dinero entre mis cuentas
  Para mover fondos correctamente


  Background:

    Given el usuario se encuentra autenticado en ParaBank


  @account

  Scenario: Crear una segunda cuenta para realizar transferencia

    Given el usuario tiene al menos dos cuentas bancarias

    Then la nueva cuenta debe crearse correctamente

  @transfer

  Scenario: Transferir dinero entre dos cuentas

    Given el usuario tiene al menos dos cuentas bancarias

    When el usuario transfiere "50" dolares a la nueva cuenta

    Then la transferencia se realiza correctamente  