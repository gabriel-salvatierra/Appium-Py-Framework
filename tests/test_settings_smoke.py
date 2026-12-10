from pages.settings_page import SettingsPage


def test_open_android_settings(driver):
    settings = SettingsPage(driver).open()
    assert settings.is_loaded()


def test_navigate_to_network_settings(driver):
    settings = SettingsPage(driver).open()
    settings.open_network_settings()
    assert settings.is_internet_option_visible()
    