from selenium.webdriver.common.by import By


class OrderFeedLocators:
    """Локаторы для ленты заказов."""

    # Основные элементы
    #FEED_CONTAINER = (By.CSS_SELECTOR, ".feed-container")
    ORDER_ITEMS = (By.CSS_SELECTOR, ".order-item")  # Каждый заказ

    # Модалка заказа
    #ORDER_MODAL = (By.CSS_SELECTOR, ".order-modal")
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, ".modal-close")

    # Заказы пользователя
    #USER_ORDERS = (By.CSS_SELECTOR, ".user-orders")

    # Счетчики
    ORDERS_COUNT_ALL = (By.CSS_SELECTOR, ".stats-all")
    ORDERS_COUNT_TODAY = (By.CSS_SELECTOR, ".stats-today")

    # Секции
    PROGRESS_SECTION = (By.CSS_SELECTOR, ".progress-section")
    DONE_SECTION = (By.CSS_SELECTOR, ".done-section")

    # Первый заказ для клика
    #FIRST_ORDER = (By.CSS_SELECTOR, ".order-item:first-child")

    # Статистика
    STATISTICS_CONTAINER = (By.CSS_SELECTOR, ".statistics")

    # Ошибки
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")


    #FEED_CONTAINER = (By.CSS_SELECTOR, "main.lt, div.lt, section[class*='feed']")  # Stable for feed (inspect /feed — class 'lt')
    #FIRST_ORDER = (By.CSS_SELECTOR, "div.lt__orders-list div.lt__order:first-child, div[class*='order']:first-child")  # First order
    #ORDER_MODAL = (By.CSS_SELECTOR, "div.Modal_modal__container, div[class*='modal']")  # Modal
   # MODAL_CLOSE = (By.CSS_SELECTOR, "button.Modal_closeButton, .modal__close")  # X button
    #USER_ORDERS = (By.CSS_SELECTOR, "div.lt__orders-list div.lt__order, div[class*='order-list'] div[class*='order']")  # All orders
    #ORDER_STATUS = (By.CSS_SELECTOR, ".status, [class*='status']")  # Status in order card
    #ORDER_FORM_NAME = (By.CSS_SELECTOR, "input[name='name']")  # Name in order modal
    #ORDER_FORM_PHONE = (By.CSS_SELECTOR, "input[name='phone']")  # Phone
    #ORDER_SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], .button_type_primary")  # Submit order

    FEED_CONTAINER = (By.CSS_SELECTOR, "main.lt, div.profile__feed, section[class*='feed']")  # Stable feed (inspect /feed — main.lt)
    FIRST_ORDER = (By.CSS_SELECTOR, "div.lt__orders-list div.lt__order:first-child, .order-card:first-child")  # First order
    #ORDER_MODAL = (By.CSS_SELECTOR, "div.Modal_modal__container, .modal-container")  # Modal
    #MODAL_CLOSE = (By.CSS_SELECTOR, "button.Modal_closeButton, .modal-close")  # X
    USER_ORDERS = (By.CSS_SELECTOR, "div.lt__orders-list div.lt__order, .order-list .order-card")  # Orders
    #ORDER_STATUS = (By.CSS_SELECTOR, ".order-status, .status, [class*='status']")  # Status in card
    # Добавили: актуальные селекторы по HTML /feed (2024 версия StellarBurgers)
    #FEED_TITLE = (By.CSS_SELECTOR, "h1.text_type_main-large")  # "Лента заказов"
    #FEED_LIST = (By.CSS_SELECTOR, "ul.OrderFeed_list__OLh59")  # Список заказов
    #FIRST_ORDER_LINK = (By.CSS_SELECTOR,"ul.OrderFeed_list__OLh59 li.OrderHistory_listItem__2x95r:first-child a.OrderHistory_link__1iNby")  # Первый заказ (link)
    #USER_ORDERS_LIST = (By.CSS_SELECTOR, "ul.OrderFeed_list__OLh59 li.OrderHistory_listItem__2x95r")  # Все li заказов
    #ORDER_STATUS = (By.CSS_SELECTOR, "p.OrderHistory_hidden__1LtCd")  # Статус "Выполнен" (green)
    #ORDER_NUMBER = (By.CSS_SELECTOR, "p.text_type_digits-default")  # #ID заказа
    # Modal (generic, fallback from main)
    #ORDER_MODAL = (By.CSS_SELECTOR, "div[class*='Modal']")  # Любая модалка (если __container не матчит)
    #MODAL_CLOSE = (By.CSS_SELECTOR, "button[class*='close'], svg[class*='close']")  # Close button/icon
    # Form (for order modal)
    #ORDER_FORM_NAME = (By.CSS_SELECTOR, "input[placeholder='Имя']")
    #ORDER_FORM_PHONE = (By.CSS_SELECTOR, "input[placeholder='Телефон']")
    #ORDER_SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")  # Submit in form
    # Добавили: актуальные селекторы по HTML /feed (2024 версия StellarBurgers)
    FEED_TITLE = (By.CSS_SELECTOR, "h1.text_type_main-large")  # "Лента заказов"
    FEED_LIST = (By.CSS_SELECTOR, "ul.OrderFeed_list__OLh59")  # Список заказов
    FIRST_ORDER_LINK = (By.CSS_SELECTOR,
                        "ul.OrderFeed_list__OLh59 li.OrderHistory_listItem__2x95r:first-child a.OrderHistory_link__1iNby")  # Первый заказ (link)
    USER_ORDERS_LIST = (By.CSS_SELECTOR, "ul.OrderFeed_list__OLh59 li.OrderHistory_listItem__2x95r")  # Все li заказов
    ORDER_STATUS = (By.CSS_SELECTOR, "p.OrderHistory_hidden__1LtCd")  # Статус "Выполнен" (green)
    ORDER_NUMBER = (By.CSS_SELECTOR, "p.text_type_digits-default")  # #ID заказа
    # Modal (generic, fallback from main)
    ORDER_MODAL = (By.CSS_SELECTOR, "div[class*='Modal']")  # Любая модалка (если __container не матчит)
    MODAL_CLOSE = (By.CSS_SELECTOR, "button[class*='close'], svg[class*='close']")  # Close button/icon
    # Form (for order modal)
    ORDER_FORM_NAME = (By.CSS_SELECTOR, "input[placeholder='Имя']")
    ORDER_FORM_PHONE = (By.CSS_SELECTOR, "input[placeholder='Телефон']")
    ORDER_SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")  # Submit in form
    # Добавили: селекторы для order details modal (Test 1) и creation form (Test 2)
    ORDER_DETAILS_MODAL = (By.CSS_SELECTOR,
                           "div[class*='Modal'], div.IngredientDetails, div.Modal_modal")  # Generic details
    ORDER_DETAILS_CLOSE = (By.CSS_SELECTOR, "button.Modal_closeButton, svg[role='button']")  # Close in details
    # Для creation form (Test 2, fallback)
    ORDER_FORM_CONTAINER = (By.CSS_SELECTOR, "form, div[class*='form']")  # Form in modal