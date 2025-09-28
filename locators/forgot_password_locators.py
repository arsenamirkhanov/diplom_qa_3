from selenium.webdriver.common.by import By

class ForgotPasswordLocators:
    # Phase 1 (email)
    FORGOT_TITLE = (By.CSS_SELECTOR, "h2")  # <h2>Восстановление пароля</h2>
    EMAIL_INPUT = (By.CSS_SELECTOR, "input.input__textfield")  # Универсальный: class для email в phase 1
    # Fallback в page: (By.XPATH, "//input[@placeholder='Email' or @name='email']")
    RESET_BUTTON = (By.XPATH, "//button[contains(text(), 'Восстановить')]")

    # Phase 2 (password + code, по твоему HTML)
    NEW_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")  # <input type="password" ...>
    CODE_INPUT = (By.CSS_SELECTOR, "input[type='text']")  # <input type="text" ...> для кода (единственный text в phase 2)
    SAVE_BUTTON = (By.XPATH, "//button[contains(text(), 'Сохранить')]")

    # Show/hide
    SHOW_PASSWORD_ICON = (By.CSS_SELECTOR, ".input__icon-action svg")  # Клик на SVG внутри .input__icon.input__icon-action (по HTML)

    # Общие
    ERROR_LOCATOR = (By.CSS_SELECTOR, ".input__error, .text_color_error")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".text_color_success, p:contains('пароль')")  # Если success
    SECOND_PHASE_CONTAINER = (By.CSS_SELECTOR, ".Auth_form__3qKeq")  # Form в phase 2