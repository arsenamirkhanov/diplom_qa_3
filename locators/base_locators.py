from selenium.webdriver.common.by import By


class BaseLocators:
    """Общие локаторы для всех страниц (loading, errors и т.д.)."""

    LOADING_SPINNER = (By.CSS_SELECTOR, "[class*='loading'], .spinner, .Modal_modal__loading__3534A")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".input__error, .error-message, .text_color_error")
    MODAL_OVERLAY = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, ".Modal_modal__close__TnseK, .modal-close")