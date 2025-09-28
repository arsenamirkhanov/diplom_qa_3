from selenium.webdriver.common.by import By


class LoginLocators:
    """Локаторы для страницы логина (/login). Точные на основе предоставленного HTML."""

    # Заголовок страницы
    LOGIN_TITLE = (By.XPATH, "//h2[text()='Вход']")  # <h2>Вход</h2>

    # Поле Email (первое поле: type="text" name="name" class="input__textfield")
    EMAIL_INPUT = (By.CSS_SELECTOR, ".input_type_text .input__textfield")  # Или "input[name='name']" / input[placeholder via label, but no placeholder on input

    # Поле Password (type="password" class="input__textfield")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")  # Или ".input_type_password .input__textfield"

    # Кнопка "Войти"
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")  # Или ".button_button_type_primary"

    # Ссылка "Зарегистрироваться"
    REGISTER_LINK = (By.CSS_SELECTOR, "a[href='/register']")  # <a class="Auth_link__1fOlj" href="/register">

    # Ссылка "Восстановить пароль"
    FORGOT_PASSWORD_LINK = (By.CSS_SELECTOR, "a[href='/forgot-password']")  # <a class="Auth_link__1fOlj" href="/forgot-password">

    # Иконка показа пароля (глаз)
    SHOW_PASSWORD_BUTTON = (By.CSS_SELECTOR, ".input__icon svg")  # <svg> в .input__icon.input__icon-action

    # Сообщение об ошибке (под полями, если fail)
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".input__error, .text_color_error, .Auth_error")  # Красный текст (inspect после неверного ввода)
    #тоже самое
    LOGIN_ERROR = (By.CSS_SELECTOR, ".input__error, .text_color_error, [class*='error'], .error, .text.text_type_main")  # Fallback для ошибки
