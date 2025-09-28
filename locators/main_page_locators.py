from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы для главной страницы. Добавлены XPath для sauce/filling (по h2 ul first <a>, counter)."""

    # Header и табы
    MAIN_LOGO = (By.CSS_SELECTOR, ".AppHeader_header__logo__2D0X2 a")

    CONSTRUCTOR_TAB = (By.CSS_SELECTOR, "a.AppHeader_header__link__3D_hX[href='/']")
    ORDER_FEED_TAB = (By.CSS_SELECTOR, "a.AppHeader_header__link__3D_hX[href='/feed']")
    PERSONAL_ACCOUNT_TAB = (By.CSS_SELECTOR, "a.AppHeader_header__link__3D_hX[href='/account']")

    # Табы секций
    BUNS_SECTION_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__1SPyG') and .//span[text()='Булки']]")
    SAUCES_SECTION_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__1SPyG') and .//span[text()='Соусы']]")
    FILLINGS_SECTION_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab__1SPyG') and .//span[text()='Начинки']]")

    # Ингредиенты (bun CSS, sauce/filling XPath по h2 ul first <a>)
    BUN_INGREDIENT_FIRST = (By.CSS_SELECTOR, ".BurgerIngredient_ingredient__1TVf6:first-of-type")  # Первая булка (default)

    SAUCE_INGREDIENT_FIRST = (By.XPATH,
                              "//h2[contains(text(),'Соусы')]/following-sibling::ul/a[contains(@class,'BurgerIngredient_ingredient__1TVf6')][1]")  # 'Соусы' Russian
    FILLING_INGREDIENT_FIRST = (By.XPATH,
                                "//h2[contains(text(),'Начинки')]/following-sibling::ul/a[contains(@class,'BurgerIngredient_ingredient')][1]")  # Russian 'Начинки'                        "//h2[contains(text(),'Начинки')]/following-sibling::ul/a[contains(@class,'BurgerIngredient_ingredient__1TVf6')][1]")  # 'Начинки'

    # Счётчики (bun CSS, sauce/filling XPath к p.counter в first <a>)
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, ".counter_counter__num__3nue1")  # Общий (fallback)
    BUN_COUNTER_FIRST = (By.CSS_SELECTOR, ".BurgerIngredient_ingredient__1TVf6:first-of-type .counter_counter__num__3nue1")

    SAUCE_COUNTER_FIRST = (By.XPATH, "//h2[contains(text(),'Соусы')]/following-sibling::ul/a[contains(@class,'BurgerIngredient_ingredient__1TVf6')][1]//p[contains(@class,'counter_counter__num__3nue1')]")  # Counter первого соуса

    FILLING_COUNTER_FIRST = (By.XPATH, "//h2[contains(text(),'Начинки')]/following-sibling::ul/a[contains(@class,'BurgerIngredient_ingredient__1TVf6')][1]//p[contains(@class,'counter_counter__num__3nue1')]")  # Counter первой начинки

    # Цена/название
    INGREDIENT_PRICE = (By.CSS_SELECTOR, ".BurgerIngredient_ingredient__price__3p5Rm")
    INGREDIENT_NAME = (By.CSS_SELECTOR, ".BurgerIngredient_ingredient__text__yp3dH")

    # Конструктор
    BASKET_LIST = (By.CSS_SELECTOR, ".BurgerConstructor_basket__list__l9dp_")

    TOP_BUN_SLOT = (By.CSS_SELECTOR, ".constructor-element_pos_top")
    BOTTOM_BUN_SLOT = (By.CSS_SELECTOR, ".constructor-element_pos_bottom")
    MIDDLE_SLOT_CONTAINER = (By.CSS_SELECTOR, ".BurgerConstructor_basket__listContainer__3P_AM")

    FILLED_TOP_BUN = (By.CSS_SELECTOR, ".constructor-element_pos_top:not([alt*='Перетяните'])")
    FILLED_MIDDLE_INGREDIENT = (By.CSS_SELECTOR, ".constructor-element:not(.constructor-element_pos_top):not(.constructor-element_pos_bottom)")

    # Цена
    TOTAL_PRICE = (By.CSS_SELECTOR, ".BurgerConstructor_basket__totalContainer__2Z-ho .text_type_digits-medium")

    # Кнопка заказа
    ORDER_BUTTON_UNAUTH = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
    ORDER_BUTTON_AUTH = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")

    # Модалки
    INGREDIENT_MODAL = (By.CSS_SELECTOR, ".Modal_modal__P3_V5:not(.Modal_modal__loading__3534A)")
    ORDER_MODAL = (By.CSS_SELECTOR, ".Modal_modal__title_shadow__3ikwq")
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, ".Modal_modal__close__TnseK")
    LOADING_MODAL = (By.CSS_SELECTOR, ".Modal_modal__loading__3534A")

    # Ошибки
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".text_color_error, .input__error")


    MODAL_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Modal')]//button[contains(text(), 'Оформить заказ')]")  # Button in modal


    MODAL_ERROR = (By.CSS_SELECTOR, ".Modal_modal__container .text_color_error, .Modal_modal__container [class*='error'], .Modal_modal__container .text.text_type_main, .Modal_modal__container p:contains('корзина')")  # Fallback for error in modal

