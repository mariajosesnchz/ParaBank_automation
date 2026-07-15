# Proyecto de Automatización de Pruebas para ParaBank

Este proyecto contiene una suite de pruebas automatizadas para la aplicación web **ParaBank** https://parabank.parasoft.com/parabank/index.htm, desarrollada utilizando **Python**, **Selenium WebDriver**, **Pytest** y **Pytest-BDD**, siguiendo el patrón de diseño **Page Object Model (POM)**.

## Descripción

La suite de pruebas automatiza los principales flujos funcionales de la aplicación ParaBank mediante escenarios escritos en **Gherkin**, permitiendo una mejor legibilidad y mantenimiento de las pruebas.

Actualmente se encuentran automatizados los siguientes escenarios:

- Registro e inicio de sesión exitoso.
- Creación de una segunda cuenta bancaria.
- Transferencia de fondos entre cuentas.

## Tecnologías utilizadas

- Python 3.13
- Selenium WebDriver
- Pytest
- Pytest-BDD
- Faker
- WebDriver Manager

## Requisitos

- Python 3.13 o superior
- pip
- Google Chrome instalado

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/mariajosesnchz/Parabank_automation.git
```

2. Ingresar al directorio del proyecto:

```bash
cd Parabank_automation
```

3. Crear un entorno virtual:

```bash
python -m venv .venv
```

4. Activar el entorno virtual.

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

5. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Estructura del Proyecto

```text
Parabank_automation/
│
├── features/              # Escenarios en Gherkin
├── steps/                 # Definición de pasos (BDD)
├── pages/                 # Page Objects
├── locators/              # Localizadores de elementos
├── utils/                 # Utilidades y generación de datos
├── reports/               # Reportes HTML
├── conftest.py            # Fixtures de Pytest
├── pytest.ini             # Configuración de Pytest
├── requirements.txt       # Dependencias del proyecto
└── README.md
```

## Escenarios Automatizados

### Registro e inicio de sesión

- Navegación al formulario de registro.
- Registro de un nuevo usuario.
- Inicio de sesión con el usuario registrado.
- Validación del acceso exitoso.

### Gestión de cuentas

- Creación de una nueva cuenta bancaria.
- Validación de la creación de la cuenta.

### Transferencia de fondos

- Transferencia entre cuentas del mismo usuario.
- Validación de la transferencia exitosa.

## Ejecutar las pruebas

Ejecutar todas las pruebas:

```bash
pytest -v -s
```

## Reportes

Al finalizar la ejecución, se genera automáticamente un reporte HTML dentro de la carpeta:

```text
reports/
```

## Patrón de diseño

El proyecto implementa el patrón **Page Object Model (POM)** para separar la lógica de automatización de la definición de los casos de prueba, facilitando el mantenimiento y la reutilización del código.

Además, se utiliza **Pytest-BDD** para definir los escenarios mediante lenguaje Gherkin, mejorando la legibilidad y acercando los casos de prueba al lenguaje de negocio.