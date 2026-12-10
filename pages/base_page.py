from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find_visible(self, locator: tuple[str, str]):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator: tuple[str, str]):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    def is_displayed(self, locator: tuple[str, str]) -> bool:
        return self.find_visible(locator).is_displayed()
    