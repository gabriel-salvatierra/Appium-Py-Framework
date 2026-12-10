# Appium-Py-Framework

Mobile test automation framework built with **Python**, **Pytest**, **Appium (UiAutomator2)**, and **Allure Report** using the **Page Object Model (POM)** pattern, configured with automated headless Android emulator execution in **GitHub Actions**.

## Tech Stack
- **Language:** Python 3.13+
- **Test Runner:** Pytest
- **Mobile Automation:** Appium 3 (`uiautomator2` driver)
- **Reporting:** Allure Report (`allure-pytest`, single-file HTML output + automatic failure screenshots)
- **CI/CD:** GitHub Actions (`reactivecircus/android-emulator-runner@v2`, headless Pixel 8 API 35 emulator)
- **Target Platform:** Android (Pixel 8 Emulator, API 35)

## Project Structure
```text
Appium-Py-Framework/
├── .github/
│   └── workflows/
│       └── android-tests.yml   # CI pipeline running headless Android emulator + Allure generation
├── pages/
│   ├── __init__.py
│   ├── base_page.py            # Shared explicit waits and element interaction helpers
│   └── settings_page.py        # Page Object with @allure.step actions & system dialog handling
├── tests/
│   └── test_settings_smoke.py
├── conftest.py                 # Appium WebDriver fixture & pytest failure screenshot hook
├── requirements.txt
└── README.md
```

## Key Features
- **Page Object Model (POM):** Encapsulates element locators, explicit waits, and screen actions (`BasePage`, `SettingsPage`) cleanly separated from test assertions.
- **Step-Level Allure Reporting:** Uses `@allure.step` decorators across page methods to generate readable execution timelines.
- **Automatic Failure Screenshots:** A custom `pytest_runtest_makereport` hook in `conftest.py` captures and attaches a device PNG screenshot to the Allure report whenever a test fails.
- **Headless CI/CD Pipeline:** Runs automatically on every push and pull request using a headless Android API 35 emulator, generating a standalone single-file HTML Allure report uploaded as a downloadable build artifact.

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

4. **Run Tests & Generate Allure Results (Terminal 2):**
   ```bash
   pytest -v --alluredir=allure-results
   ```

5. **Generate & View the Allure Report Locally (Optional, requires Allure CLI):**
   ```bash
   allure generate allure-results --clean --single-file -o allure-report
   ```
   Open `allure-report/index.html` directly in your browser.

## CI/CD & Test Reports
Every push to `main` triggers the **`.github/workflows/android-tests.yml`** workflow:
1. Boots a headless Pixel 8 (API 35) Android emulator with hardware-independent rendering.
2. Starts Appium and executes the Pytest suite with `--alluredir=allure-results`.
3. Builds a self-contained single-file Allure HTML report (`--single-file`) even if tests fail (`if: always()`).
4. Uploads **`allure-report`** to the workflow run's **Artifacts** section for download and inspection.