import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.main_page import MainPage
from utils.constants import Constants


@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Тест 1: Переход в личный кабинет с главной страницы")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.personal_account
    @pytest.mark.smoke
    def test_go_to_personal_account_from_main_page(self, driver, main_page, login_page):
        with allure.step("Логин пользователя"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)
            assert "login" not in driver.current_url, "Логин не удался"
            print(f"URL after login: {driver.current_url}")

        with allure.step("Открытие главной страницы"):
            main_page.open()
            assert main_page.is_main_page_displayed(), "Главная страница не загрузилась"
            print(f"URL on main: {driver.current_url}")

        with allure.step("Клик по вкладке 'Личный кабинет'"):
            main_page.click_personal_account()
            profile_page = ProfilePage(driver)
            # Wait URL only (no content to avoid crash)
            try:
                WebDriverWait(driver, 10).until(EC.url_contains(Constants.PROFILE_URL))
            except TimeoutException:
                print("URL change timeout — check redirect")
            print(f"URL after click personal: {driver.current_url}")
            try:
                allure.attach(driver.get_screenshot_as_png(), "After click personal (check no white)", allure.attachment_type.PNG)
            except WebDriverException as e:
                print(f"Screenshot fail: {e} — session lost?")

        with allure.step("Проверка перехода"):
            current_url = driver.current_url
            assert Constants.PROFILE_URL in current_url, f"Не перешли в личный кабинет (URL: {current_url})"
            if not profile_page.is_profile_page_displayed():
                print(f"Profile not displayed. Possible white screen or redirect to login. URL: {current_url}")
            assert profile_page.is_profile_page_displayed(), "Страница профиля не загрузилась (white screen or auth fail?)"
            assert profile_page.is_logged_in_visible(), "Пользователь не авторизован в профиле"
            try:
                allure.attach(driver.get_screenshot_as_png(), "Profile page loaded", allure.attachment_type.PNG)
            except WebDriverException as e:
                print(f"Final screenshot fail: {e}")

    @allure.title("Тест 2: Переход в историю заказов")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.personal_account
    def test_go_to_order_history(self, driver, login_page, main_page, profile_page):
        with allure.step("Логин пользователя"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)
            assert "login" not in driver.current_url, "Логин не удался"

        with allure.step("Навигация в профиль"):
            main_page.open()
            main_page.click_personal_account()
            try:
                WebDriverWait(driver, 10).until(EC.url_contains(Constants.PROFILE_URL))
            except TimeoutException:
                print("Profile URL timeout")
            print(f"URL after profile nav: {driver.current_url}")
            try:
                allure.attach(driver.get_screenshot_as_png(), "Profile after nav (no white)", allure.attachment_type.PNG)
            except WebDriverException:
                pass
            assert profile_page.is_profile_page_displayed(), "Страница профиля не загрузилась"

        with allure.step("Клик по истории заказов"):
            profile_page.click_order_history()

        with allure.step("Проверка перехода"):
            current_url = driver.current_url
            print(f"URL after order history: {current_url}")
            assert Constants.ORDER_HISTORY_URL in current_url, f"Не перешли в историю заказов (URL: {current_url})"
            assert profile_page.is_order_history_visible(), "История заказов не видна"
            try:
                allure.attach(driver.get_screenshot_as_png(), "Order history loaded", allure.attachment_type.PNG)
            except WebDriverException:
                pass

    @allure.title("Тест 3: Выход из аккаунта")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.personal_account
    @pytest.mark.smoke
    def test_logout_from_account(self, driver, login_page, main_page, profile_page):
        with allure.step("Логин пользователя"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)
            assert "login" not in driver.current_url, "Логин не удался"

        with allure.step("Навигация в профиль"):
            main_page.open()
            main_page.click_personal_account()
            try:
                WebDriverWait(driver, 10).until(EC.url_contains(Constants.PROFILE_URL))
            except TimeoutException:
                print("Profile URL timeout")
            profile_page.wait_for_loading()
            print(f"URL in profile for logout: {driver.current_url}")
            assert profile_page.is_profile_page_displayed(), "Страница профиля не загрузилась"

        with allure.step("Клик по кнопке выхода"):
            profile_page.click_logout()
            # Wait for redirect (handled in page, but extra check)
            try:
                WebDriverWait(driver, 10).until(EC.url_contains(Constants.LOGIN_URL))
            except TimeoutException:
                print("Logout redirect timeout — check app")

        with allure.step("Проверка выхода"):
            current_url = driver.current_url
            print(f"URL after logout: {current_url}")
            assert Constants.LOGIN_URL in current_url, f"Не вышли из аккаунта (URL: {current_url})"
            # Robust: Check login form visible (even if URL same)
            assert login_page.is_email_input_visible(), "Поля логина не видны после выхода"
            try:
                allure.attach(driver.get_screenshot_as_png(), "After logout (login page)", allure.attachment_type.PNG)
            except WebDriverException:
                pass

    @allure.title("Тест 4: Переход в конструктор из личного кабинета")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.personal_account
    def test_go_to_constructor_from_personal_account(self, driver, login_page, main_page, profile_page):
        with allure.step("Логин пользователя"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)

        with allure.step("Навигация в профиль"):
            main_page.open()
            main_page.click_personal_account()
            try:
                WebDriverWait(driver, 10).until(EC.url_contains(Constants.PROFILE_URL))
            except TimeoutException:
                print("Profile URL timeout")
            profile_page.wait_for_loading()
            print(f"URL in profile for constructor: {driver.current_url}")
            assert profile_page.is_profile_page_displayed(), "Страница профиля не загрузилась"

        with allure.step("Клик по ссылке конструктора"):
            profile_page.click_constructor_link()

        with allure.step("Проверка перехода"):
            main_page.wait_for_loading()
            current_url = driver.current_url
            print(f"URL after constructor link: {current_url}")
            assert Constants.MAIN_URL in current_url, f"Не перешли в конструктор (URL: {current_url})"
            assert main_page.is_main_page_displayed(), "Конструктор не загружен"
            try:
                allure.attach(driver.get_screenshot_as_png(), "Constructor from profile", allure.attachment_type.PNG)
            except WebDriverException:
                pass

    @allure.title("Тест 5: Переход в конструктор через логотип из личного кабинета")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.personal_account
    def test_go_to_constructor_via_logo_from_personal_account(self, driver, login_page, main_page, profile_page):
        with allure.step("Логин пользователя"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)

        with allure.step("Навигация в профиль"):
            main_page.open()
            main_page.click_personal_account()
            try:
                WebDriverWait(driver, 10).until(EC.url_contains(Constants.PROFILE_URL))
            except TimeoutException:
                print("Profile URL timeout")
            profile_page.wait_for_loading()
            print(f"URL in profile for logo: {driver.current_url}")
            assert profile_page.is_profile_page_displayed(), "Страница профиля не загрузилась"

        with allure.step("Клик по логотипу"):
            profile_page.click_logo()

        with allure.step("Проверка перехода"):
            main_page.wait_for_loading()
            current_url = driver.current_url
            print(f"URL after logo click: {current_url}")
            assert Constants.MAIN_URL in current_url, f"Не перешли через логотип (URL: {current_url})"
            assert main_page.is_main_page_displayed(), "Конструктор не загружен"
            try:
                allure.attach(driver.get_screenshot_as_png(), "Constructor via logo from profile", allure.attachment_type.PNG)
            except WebDriverException:
                pass