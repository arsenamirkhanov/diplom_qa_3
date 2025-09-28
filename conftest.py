import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.os_manager import ChromeType
import warnings
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage
from utils.constants import Constants
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException


@pytest.fixture(scope="function")  # Function for stability (new driver per test, no lost)
def driver():
    driver = None
    try:
        # System chromedriver (brew for M1)
        service = Service("/opt/homebrew/bin/chromedriver")  # Apple Silicon
        # Intel fallback: service = Service("/usr/local/bin/chromedriver")

        options = webdriver.ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-plugins")
        options.add_argument("--disable-default-apps")
        options.add_argument("--no-first-run")  # No first run popup
        options.add_argument("--disable-autofill")
        options.add_argument("--disable-password-generation")
        options.add_argument("--disable-save-password-bubble")  # Disable save password popup
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("useAutomationExtension", False)
        options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-web-security")  # JS/CORS
        options.add_argument("--disable-notifications")  # No notifications
        options.add_argument("--no-proxy-server")  # No proxy issues
        options.add_argument("--disable-logging")  # No console log crash
        options.add_argument("--page-load-strategy=eager")  # Eager load (no full JS wait)
        options.add_argument("--remote-debugging-port=0")  # Auto port, no conflict

        driver = webdriver.Chrome(service=service, options=options)

    except Exception as e:
        print(f"System chromedriver failed: {e}")

        # Fallback: WebDriverManager
        try:
            service = Service(ChromeDriverManager(chrome_type=ChromeType.GOOGLE).install())
            options = webdriver.ChromeOptions()
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)
            options.add_argument("--disable-autofill")
            options.add_argument("--disable-password-generation")
            options.add_argument("--disable-save-password-bubble")
            options.add_argument("--page-load-strategy=eager")
            options.add_argument("--no-proxy-server")
            options.add_argument("--disable-logging")

            driver = webdriver.Chrome(service=service, options=options)

        except Exception as e2:
            print(f"WebDriverManager failed: {e2}")
            raise Exception("Не удалось запустить ChromeDriver. Установите: brew install chromedriver")

    if driver:
        driver.maximize_window()
        driver.implicitly_wait(Constants.DEFAULT_TIMEOUT)
        yield driver
        try:
            driver.quit()
            print("Driver quit successful")
        except WebDriverException as e:
            print(f"Driver quit failed: {e} — session already lost")
    else:
        raise Exception("Не удалось инициализировать драйвер")


# Alias: browser = driver
@pytest.fixture
def browser(driver):
    return driver


# Fixtures для страниц (scope function for isolation)
@pytest.fixture(scope="function")
def main_page(driver):
    return MainPage(driver)


@pytest.fixture(scope="function")
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture(scope="function")
def forgot_password_page(driver):
    return ForgotPasswordPage(driver)




@pytest.fixture(scope="function")
def order_feed_page(driver):
    return OrderFeedPage(driver)


@pytest.fixture(scope="function")
def profile_page(driver):
    return ProfilePage(driver)


# Hook для Allure: fix KeyError
def pytest_report_teststatus(report):
    if report.when == "call" and report.failed and hasattr(report, 'nodeid') and report.nodeid:
        allure.attach(f"Test {report.nodeid} failed", name="Status", attachment_type=allure.attachment_type.TEXT)


# Fixture для скриншотов (safe, check session, no crash)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        try:
            driver = item.funcargs.get('driver') or item.funcargs.get('browser')
            if driver and hasattr(driver, 'session_id') and driver.session_id:
                screenshot = driver.get_screenshot_as_png()
                allure.attach(screenshot, name="Screenshot on failure", attachment_type=allure.attachment_type.PNG)
            else:
                print("Screenshot skipped — session lost or no driver")
        except Exception as e:
            print(f"Не удалось сделать скриншот: {e} — session lost?")


# Teardown check
@pytest.fixture(autouse=True)
def test_failure_check(request):
    yield
    rep = request.node.rep_call if hasattr(request.node, 'rep_call') else None
    if rep and rep.failed:
        print("Test failed - screenshot attached")
    else:
        print("Test completed successfully")