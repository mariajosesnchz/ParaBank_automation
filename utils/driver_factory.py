from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


class DriverFactory:

    @staticmethod
    def get_driver(browser="chrome"):
        """
        Inicializa y retorna una instancia del navegador.
        """

        if browser.lower() == "chrome":
            options = Options()

            # Configuraciones del navegador
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            options.add_argument("--disable-infobars")

            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=options
            )

            driver.maximize_window()

            return driver

        raise ValueError(f"Navegador '{browser}' no soportado.")