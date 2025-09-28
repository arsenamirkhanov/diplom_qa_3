from .base_page import BasePage
from locators.profile_locators import ProfileLocators
from utils.constants import Constants
import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By


class ProfilePage(BasePage):
    """
    Страница личного кабинета.
    Содержит методы для навигации, редактирования профиля, истории заказов и выхода.
    """

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ProfileLocators()
        self.wait = WebDriverWait(driver, 10)  # Global 10s for navigation/clicks

    @allure.step("Открытие страницы профиля")
    def open(self):
        """Открывает личный кабинет и ждет загрузки (direct URL, soft)."""
        print(f"Opening profile URL: {Constants.PROFILE_URL}")  # Debug
        self.go_to_url(Constants.PROFILE_URL)
        self.wait_for_loading()
        # No strict wait — test will check is_profile_page_displayed()

    @allure.step("Навигация в профиль через main (после login)")
    def navigate_to_profile(self, main_page):
        """Альтернатива open(): Main → click personal account."""
        print(f"Current URL before click: {self.driver.current_url}")  # Debug
        main_page.click_personal_account()
        # Wait for URL change (global 10s)
        try:
            self.wait.until(EC.url_contains(Constants.PROFILE_URL))
        except TimeoutException:
            print("URL change timeout — check redirect")
        self.wait_for_loading()
        print(f"URL after click: {self.driver.current_url}")  # Debug
        # No assert here — test checks
        assert Constants.PROFILE_URL in self.driver.current_url, f"Redirect fail: expected {Constants.PROFILE_URL}, got {self.driver.current_url}"

    @allure.step("Проверка отображения страницы профиля")
    def is_profile_page_displayed(self):
        """Проверяет видимость (or on form, title, logged user, short 5s)."""
        checks = [
            self.is_element_visible_with_wait(self.locators.PROFILE_FORM, 5),
            self.is_element_visible_with_wait(self.locators.PROFILE_TITLE, 5),
            self.is_element_visible_with_wait(self.locators.LOGGED_IN_USER, 5)
        ]
        result = any(checks)
        if not result:
            print(f"Profile checks failed. URL: {self.driver.current_url}. Possible white screen or redirect.")
        return result

    @allure.step("Клик по истории заказов")
    def click_order_history(self):
        """Переходит в историю заказов."""
        element = self.wait.until(EC.element_to_be_clickable(self.locators.ORDER_HISTORY_TAB))
        element.click()
        self.wait_for_loading()

    @allure.step("Проверка видимости истории заказов")
    def is_order_history_visible(self):
        """Проверяет, загружена ли история заказов (fallback to account div)."""
        return self.is_element_visible_with_wait(self.locators.ORDER_HISTORY_LIST, 5)

    @allure.step("Клик по кнопке выхода")
    def click_logout(self):
        """Выполняет выход из аккаунта (JS click + wait redirect)."""
        # Find button
        element = self.wait.until(EC.presence_of_element_located(self.locators.LOGOUT_BUTTON))
        # Always JS click (reliable for app event)
        self.driver.execute_script("arguments[0].click();", element)
        print("Logout clicked via JS")  # Debug
        # Wait for redirect to login (10s)
        try:
            self.wait.until(EC.url_contains(Constants.LOGIN_URL))
            print("Logout redirect to login OK")
        except TimeoutException:
            print("Logout no redirect — check app behavior")
        self.wait_for_loading()

    @allure.step("Клик по ссылке конструктора")
    def click_constructor_link(self):
        """Переходит в конструктор из профиля."""
        element = self.wait.until(EC.element_to_be_clickable(self.locators.CONSTRUCTOR_LINK))
        element.click()
        self.wait_for_loading()

    @allure.step("Клик по логотипу")
    def click_logo(self):
        """Переходит на главную через логотип."""
        element = self.wait.until(EC.element_to_be_clickable(self.locators.LOGO))
        element.click()
        self.wait_for_loading()

    @allure.step("Клик по иконке редактирования (pencil)")
    def click_edit_icon(self):
        """Кликает pencil для enable edit (inputs disabled by default)."""
        # Pencil in name input (first)
        temp_wait = WebDriverWait(self.driver, 5)
        icon = temp_wait.until(EC.element_to_be_clickable(self.locators.EDIT_ICON))
        icon.click()
        self.wait_for_loading()  # Wait inputs enabled

    @allure.step("Редактирование профиля (имя, email, пароль)")
    def edit_profile(self, name, email, password):
        """Редактирует данные профиля (click edit first)."""
        self.click_edit_icon()  # Enable inputs
        temp_wait = WebDriverWait(self.driver, 5)
        with allure.step("Ввод имени"):
            name_field = temp_wait.until(EC.visibility_of_element_located(self.locators.NAME_INPUT))
            name_field.clear()
            name_field.send_keys(name)

        with allure.step("Ввод email"):
            email_field = temp_wait.until(EC.visibility_of_element_located(self.locators.EMAIL_INPUT))
            email_field.clear()
            email_field.send_keys(email)

        with allure.step("Ввод пароля"):
            password_field = temp_wait.until(EC.visibility_of_element_located(self.locators.PASSWORD_INPUT))
            password_field.clear()
            password_field.send_keys(password)

        with allure.step("Сохранение"):
            save_button = temp_wait.until(EC.element_to_be_clickable(self.locators.SAVE_BUTTON))
            save_button.click()
            self.wait_for_loading()
            assert not self.is_error_visible(), "Ошибка при сохранении профиля"

    @allure.step("Клик по кнопке отмены")
    def click_cancel_button(self):
        """Отменяет изменения в профиле."""
        temp_wait = WebDriverWait(self.driver, 5)
        button = temp_wait.until(EC.element_to_be_clickable(self.locators.CANCEL_BUTTON))
        button.click()
        self.wait_for_loading()

    @allure.step("Проверка данных профиля")
    def get_profile_data(self):
        """Возвращает текущие данные профиля (from disabled inputs)."""
        temp_wait = WebDriverWait(self.driver, 5)
        name_field = temp_wait.until(EC.presence_of_element_located(self.locators.NAME_INPUT))
        email_field = temp_wait.until(EC.presence_of_element_located(self.locators.EMAIL_INPUT))
        try:
            password_field = temp_wait.until(EC.presence_of_element_located(self.locators.PASSWORD_INPUT))
            password = password_field.get_attribute('value') or "*****"
        except TimeoutException:
            password = "not visible"
        name = name_field.get_attribute('value') or name_field.text
        email = email_field.get_attribute('value') or email_field.text
        return {"name": name, "email": email, "password": password}

    @allure.step("Проверка авторизации (логин visible)")
    def is_logged_in_visible(self):
        """Проверяет видимость email input (logged in)."""
        return self.is_element_visible_with_wait(self.locators.LOGGED_IN_USER, 5)

    @allure.step("Проверка ошибки")
    def is_error_visible(self):
        """Проверяет видимость сообщения об ошибке."""
        return self.is_element_visible_with_wait(self.locators.ERROR_MESSAGE, 5)

    def wait_for_loading(self):
        """Ждёт полной загрузки страницы (body only, short 5s, no retry to avoid crash)."""
        temp_wait = WebDriverWait(self.driver, 5)
        try:
            temp_wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
            # No content wait — test checks displayed
        except (TimeoutException, WebDriverException) as e:
            print(f"Loading fail (body): {e}. Possible session lost.")

    def is_element_visible_with_wait(self, locator, timeout=5):
        """Вспомогательный: Проверяет видимость с wait (temporary timeout, retry 1x)."""
        temp_wait = WebDriverWait(self.driver, timeout)  # Temporary wait with numeric timeout
        for attempt in range(2):
            try:
                temp_wait.until(EC.visibility_of_element_located(locator))
                return True
            except (TimeoutException, WebDriverException) as e:
                if attempt == 1:
                    print(f"Visibility timeout on {locator}: {e}")
                else:
                    print(f"Retry visibility on {locator}")
        return False