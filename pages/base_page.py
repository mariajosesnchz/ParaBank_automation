from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utils.config import TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self, url):
        """Abre una URL."""
        self.driver.get(url)

    def find(self, locator):
        """Espera y retorna un elemento visible."""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        """Hace clic sobre un elemento."""
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def type(self, locator, text):
        """Escribe texto en un campo."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def clear(self, locator):
        """Limpia el contenido de un campo."""
        self.find(locator).clear()

    def get_text(self, locator):
        """Obtiene el texto de un elemento."""
        return self.find(locator).text

    def is_visible(self, locator):
        """Verifica si un elemento es visible."""
        try:
            return self.find(locator).is_displayed()
        except TimeoutException:
            return False

    def wait_until_clickable(self, locator):
        """Espera hasta que un elemento sea clickeable."""
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def wait_until_visible(self, locator):
        """Espera hasta que un elemento sea visible."""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def get_title(self):
        """Obtiene el título de la página."""
        return self.driver.title

    def get_current_url(self):
        """Obtiene la URL actual."""
        return self.driver.current_url

    def refresh(self):
        """Recarga la página."""
        self.driver.refresh()

    def back(self):
        """Regresa a la página anterior."""
        self.driver.back()

    def forward(self):
        """Avanza a la siguiente página."""
        self.driver.forward()

    def take_screenshot(self, path):
        """Guarda una captura de pantalla."""
        self.driver.save_screenshot(path)