from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class SettingsPage(BasePage):
    APP_PACKAGE = "com.android.settings"

    NETWORK_OPTION = (AppiumBy.XPATH, '//*[contains(@text, "Network")]')
    INTERNET_OPTION = (AppiumBy.XPATH, '//*[contains(@text, "Internet")]')

    def open(self):
        self.driver.activate_app(self.APP_PACKAGE)
        self.wait.until(lambda d: d.current_package == self.APP_PACKAGE)
        return self

    def is_loaded(self) -> bool:
        return self.is_displayed(self.NETWORK_OPTION)

    def open_network_settings(self):
        self.click(self.NETWORK_OPTION)
        return self

    def is_internet_option_visible(self) -> bool:
        return self.is_displayed(self.INTERNET_OPTION)
    