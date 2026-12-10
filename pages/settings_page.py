import allure
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class SettingsPage(BasePage):
    APP_PACKAGE = "com.android.settings"

    NETWORK_OPTION = (AppiumBy.XPATH, '//*[contains(@text, "Network")]')
    INTERNET_OPTION = (AppiumBy.XPATH, '//*[contains(@text, "Internet")]')
    SYSTEM_CLOSE_APP_BTN = (AppiumBy.ID, "android:id/aerr_close")

    def dismiss_system_dialogs(self):
        buttons = self.driver.find_elements(*self.SYSTEM_CLOSE_APP_BTN)
        if buttons:
            buttons[0].click()

    @allure.step("Open Android Settings app")
    def open(self):
        self.dismiss_system_dialogs()
        self.driver.activate_app(self.APP_PACKAGE)
        self.dismiss_system_dialogs()
        self.wait.until(lambda d: d.current_package == self.APP_PACKAGE)
        return self

    @allure.step("Verify Settings screen is loaded")
    def is_loaded(self) -> bool:
        return self.is_displayed(self.NETWORK_OPTION)

    @allure.step("Navigate to Network settings")
    def open_network_settings(self):
        self.click(self.NETWORK_OPTION)
        return self

    @allure.step("Verify Internet option is visible")
    def is_internet_option_visible(self) -> bool:
        return self.is_displayed(self.INTERNET_OPTION)
