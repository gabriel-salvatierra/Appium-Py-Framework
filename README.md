# Appium-Py-Framework

Mobile test automation framework built with **Python**, **Pytest**, and **Appium (UiAutomator2)** using the **Page Object Model (POM)** pattern.

## Tech Stack
- **Language:** Python 3.15
- **Test Runner:** Pytest
- **Mobile Automation:** Appium 3 (`uiautomator2` driver)
- **Target Platform:** Android (Pixel 8 Emulator, API 35)

## Project Structure
```text
Appium-Py-Framework/
├── pages/
│   ├── __init__.py
│   ├── base_page.py        # Shared explicit waits and element interaction helpers
│   └── settings_page.py    # Page Object for Android Settings
├── tests/
│   └── test_settings_smoke.py
├── conftest.py             # Pytest fixture managing the Appium WebDriver session
├── requirements.txt
└── README.md
```

## Local Setup & Execution

1. **Activate virtual environment & install dependencies:**
   ```bash
   source .venv/Scripts/activate
   pip install -r requirements.txt
   ```

2. **Start Android Emulator & verify ADB connection:**
   ```bash
   adb devices
   ```

3. **Start Appium Server (Terminal 1):**
   ```bash
   appium
   ```

4. **Run Tests (Terminal 2):**
   ```bash
   pytest -v
   ```
