from .base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordLocators
from utils.constants import Constants
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
import allure
from selenium.webdriver.common.by import By


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ForgotPasswordLocators()
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открытие страницы восстановления")
    def open(self):
        self.go_to_url(Constants.FORGOT_URL)
        self.wait_for_loading()
        self.wait.until(EC.presence_of_element_located(self.locators.FORGOT_TITLE))
        try:
            self.wait.until(EC.visibility_of_element_located(self.locators.EMAIL_INPUT))
        except TimeoutException:
            print("Email input wait timeout in open() — using fallback")
        assert self.is_forgot_page_displayed(), "Страница не загрузилась"

    @allure.step("Проверка отображения")
    def is_forgot_page_displayed(self):
        return self.is_element_visible_with_wait(self.locators.FORGOT_TITLE)

    @allure.step("Ввод email")
    def enter_email(self, email):
        try:
            email_field = self.wait.until(EC.visibility_of_element_located(self.locators.EMAIL_INPUT))
        except TimeoutException:
            print("EMAIL_INPUT timeout — fallback to .input__textfield")
            fallback_locator = (By.CSS_SELECTOR, ".input__textfield")
            email_field = self.wait.until(EC.visibility_of_element_located(fallback_locator))
        email_field.clear()
        email_field.send_keys(email)
        self.wait.until(lambda d: len(email_field.get_attribute('value')) > 0)

    @allure.step("Клик 'Восстановить'")
    def click_reset_button(self):
        button = self.wait.until(EC.element_to_be_clickable(self.locators.RESET_BUTTON))
        button.click()
        # Wait на phase 2
        self.wait.until(lambda d: self.is_second_phase_visible())

    @allure.step("Ввод нового пароля")
    def enter_new_password(self, password):
        password_field = self.get_password_element()
        if password_field:
            password_field.clear()
            password_field.send_keys(password)
            self.wait.until(lambda d: len(password_field.get_attribute('value')) > 0)
            return True
        else:
            print("Password field not found — skip enter")
            return False

    @allure.step("Ввод кода")
    def enter_code(self, code):
        code_field = self.wait.until(EC.visibility_of_element_located(self.locators.CODE_INPUT))
        code_field.clear()
        code_field.send_keys(code)
        return True

    @allure.step("Клик 'Сохранить'")
    def click_save_button(self):
        button = self.wait.until(EC.element_to_be_clickable(self.locators.SAVE_BUTTON))
        button.click()
        self.wait_for_loading()
        return True

    @allure.step("Клик 'Войти'")
    def click_login_link(self):
        link = self.wait.until(EC.element_to_be_clickable(self.locators.LOGIN_LINK))
        link.click()
        self.wait_for_loading()

    @allure.step("Show/hide password")
    def click_show_hide_password_icon(self):
        # Get field before toggle (cached)
        password_field = self.get_password_element()
        if not password_field:
            print("Password field not found before toggle — skip")
            return None

        # Type before
        type_before = password_field.get_attribute('type')
        print(f"Type before click: {type_before}")
        assert type_before == 'password', f"Expected 'password', got {type_before}"

        # Клик на icon
        icon = self.wait.until(EC.element_to_be_clickable(self.locators.SHOW_PASSWORD_ICON))
        icon.click()

        # Wait на toggle (use cached field)
        self.wait.until(lambda d: d.execute_script("return arguments[0].getAttribute('type');", password_field) == 'text')

        # Type after (cached)
        type_after = password_field.get_attribute('type')
        print(f"Type after click: {type_after}")
        assert type_after == 'text', f"Expected 'text' after toggle, got {type_after}"

        # Optional focus
        password_field.click()

        # Return cached field for test
        return password_field

    @allure.step("First phase visible")
    def is_first_phase_visible(self):
        return self.is_email_input_visible()

    @allure.step("Second phase visible")
    def is_second_phase_visible(self):
        locators_to_check = [self.locators.NEW_PASSWORD_INPUT, self.locators.CODE_INPUT]
        for loc in locators_to_check:
            try:
                self.wait.until(EC.visibility_of_element_located(loc))
                return True
            except TimeoutException:
                continue
        print("No phase 2 elements found")
        return False

    @allure.step("Email input visible")
    def is_email_input_visible(self):
        return self.is_element_visible_with_wait(self.locators.EMAIL_INPUT, fallback=True)

    @allure.step("Error visible")
    def is_error_visible(self):
        return self.is_element_visible_with_wait(self.locators.ERROR_LOCATOR)

    @allure.step("Error text")
    def get_error_text(self):
        return super().get_error_text()

    def is_element_visible_with_wait(self, locator, fallback=False):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            if fallback:
                print(f"Timeout on {locator} — fallback check")
                fallback_loc = (By.CSS_SELECTOR, ".input__textfield")
                try:
                    self.wait.until(EC.visibility_of_element_located(fallback_loc))
                    return True
                except TimeoutException:
                    pass
            return False

    def get_password_element(self):
        # Универсальный locator (class, не type)
        try:
            return self.wait.until(EC.presence_of_element_located(self.locators.NEW_PASSWORD_INPUT))
        except TimeoutException:
            # Fallback: input с placeholder 'Пароль'
            fallback_loc = (By.XPATH, "//input[contains(@placeholder, 'Пароль')]")
            try:
                return self.wait.until(EC.presence_of_element_located(fallback_loc))
            except TimeoutException:
                print("Password field not found (all locators failed)")
                return None

    def get_email_element(self):
        try:
            return self.wait.until(EC.presence_of_element_located(self.locators.EMAIL_INPUT))
        except TimeoutException:
            fallback_loc = (By.CSS_SELECTOR, ".input__textfield")
            return self.wait.until(EC.presence_of_element_located(fallback_loc))

    def is_code_input_visible(self):
        return self.is_element_visible_with_wait(self.locators.CODE_INPUT)

    def click_verify_button(self):
        button = self.wait.until(EC.element_to_be_clickable(self.locators.VERIFY_BUTTON))
        button.click()

    def is_success_visible(self):
        return self.is_element_visible_with_wait(self.locators.SUCCESS_MESSAGE)