from selenium.webdriver.common.by import By


class ProfileLocators:
    """Локаторы для страницы личного кабинета (обновлено под HTML)."""

    # Основные элементы
    PROFILE_FORM = (By.CSS_SELECTOR, ".Profile_profile__3dzvr")  # <div class="Profile_profile__3dzvr">
    PROFILE_TITLE = (By.CSS_SELECTOR, "a.Account_link_active__2opc9")  # Active tab 'Профиль' (href="/account/profile")

    # Табы навигации
    ORDER_HISTORY_TAB = (By.CSS_SELECTOR, "a[href='/account/order-history']")  # <a href="/account/order-history">
    ORDER_HISTORY_LIST = (By.CSS_SELECTOR, ".Account_account__vgk_w")  # Fallback: account div (on history page)

    # Форма профиля (readonly inputs)
    NAME_INPUT = (By.CSS_SELECTOR, "input[name='Name']")  # <input name="Name" value="FFFFFFFFF" disabled>
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[value*='@']")  # Email by value (meow@ya.ru), since name="name"
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")  # <input type="password" value="*****" disabled>

    SAVE_BUTTON = (By.XPATH, "//button[contains(text(), 'Сохранить')]")  # <button>Сохранить</button>
    CANCEL_BUTTON = (By.XPATH, "//button[contains(text(), 'Отмена')]")  # <button>Отмена</button>

    # Edit icon (pencil for enable inputs)
    EDIT_ICON = (By.CSS_SELECTOR, ".input__icon-action svg")  # Pencil SVG in input

    # Выход
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]")  # <button>Выход</button>

    # Ссылки
    CONSTRUCTOR_LINK = (By.CSS_SELECTOR, "a[href='/']")  # Main link to constructor (fallback)
    LOGO = (By.CSS_SELECTOR, ".AppHeader_header__logo__2D0X2 a")  # Header logo

    # Ошибки
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".input__error")

    # Проверка авторизации
    LOGGED_IN_USER = (By.CSS_SELECTOR, "input[value*='@']")  # Email input as logged in indicator