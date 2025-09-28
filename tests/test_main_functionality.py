import pytest
import allure
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait  # <-- Добавьте!
from selenium.webdriver.support import expected_conditions as EC  # Если нет
from selenium.common.exceptions import TimeoutException  # <-- Добавьте!
from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from pages.login_page import LoginPage
from utils.constants import Constants

@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.title("Тест 1: Переход на вкладку 'Конструктор'")
    @allure.severity(allure.severity_level.NORMAL)
    def test_go_to_constructor_tab(self, main_page):
        main_page.open()
        main_page.click_constructor_tab()
        assert main_page.is_section_visible("buns"), "Перешли в конструктор"

    @allure.title("Тест 2: Переход на вкладку 'Лента заказов'")
    @allure.severity(allure.severity_level.NORMAL)
    def test_go_to_order_feed_tab(self, main_page, driver):
        main_page.open()  # Открываем главную
        # Клик по вкладке (переход в /feed)
        main_page.click_order_feed_tab()
        # Assert: Проверяем переход (теперь сработает)
        assert "/feed" in main_page.get_current_url(), "Не перешли в ленту заказов (URL не содержит /feed)"


    @allure.title("Тест 3: Открытие модалки ингредиента")
    @allure.severity(allure.severity_level.NORMAL)
    def test_ingredient_modal_open(self, main_page):
        main_page.open()
        main_page.click_section("buns")
        main_page.click_ingredient("bun")
        assert main_page.is_ingredient_modal_visible(), "Модалка ингредиента не открылась"

    @allure.title("Тест 4: Закрытие модалки ингредиента")
    @allure.severity(allure.severity_level.NORMAL)
    def test_ingredient_modal_close(self, main_page):
        main_page.open()
        main_page.click_section("buns")
        main_page.click_ingredient("bun")
        main_page.click_close_modal()
        assert not main_page.is_ingredient_modal_visible(), "Модалка не закрылась"


    @allure.title("Тест 5: Авторизованный пользователь может оформить заказ")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_logged_in_user_can_make_order(self, driver, main_page, login_page):
        with allure.step("Открытие главной"):
            main_page.open()
            assert main_page.is_main_page_displayed(), "Главная не отображается"

        with allure.step("Логин"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)
            assert main_page.get_current_url() != Constants.LOGIN_URL, "Не redirect после логина"
            time.sleep(3)  # UI stable after login (cart render)

        with allure.step("Проверка авторизации"):
            assert main_page.is_logged_in(), "Не авторизован после login"

        with allure.step("Добавление булки"):
            print("=== Starting bun add ===")
            main_page.add_ingredient_to_constructor("bun")  # 1 вызов
            time.sleep(1)
            assert main_page.is_ingredient_in_constructor("bun"), "Булка не добавлена"
            print("Bun added OK")

        with allure.step("Добавление соуса"):
            print("=== Starting sauce add ===")
            main_page.add_ingredient_to_constructor("sauce")  # 1 вызов
            time.sleep(1)
            assert main_page.is_ingredient_in_constructor("sauce"), "Соус не добавлен"
            print("Sauce added OK")

        with allure.step("Проверка цены >0"):
            price = main_page.get_total_price()
            print(f"Final price: {price}")
            assert price > 0, f"Цена 0 (price={price})"

        with allure.step("Клик 'Оформить заказ'"):
            success = main_page.click_order_button()
            assert success, "Кнопка 'Оформить' не кликнута"

        with allure.step("Проверка модалки заказа"):
            assert main_page.is_order_modal_visible(), "Модалка не открылась"
            main_page.click_close_modal()
            time.sleep(0.5)

    @allure.title("Тест 6: Нельзя оформить заказ без ингредиентов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cannot_make_order_without_ingredients(self, driver, main_page, login_page):
        with allure.step("Открытие главной"):
            main_page.open()
            assert main_page.is_main_page_displayed(), "Главная не отображается"

        with allure.step("Логин"):
            login_page.open()
            time.sleep(1)

            email_visible = login_page.is_email_input_visible()
            password_visible = login_page.is_password_input_visible()
            print(f"Email visible: {email_visible}, Password: {password_visible}")
            assert email_visible and password_visible, "Fields not visible"

            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)
            time.sleep(2)

            current_url = main_page.get_current_url()
            print(f"URL after login: {current_url}")
            assert Constants.LOGIN_URL not in current_url, "Не redirect после логина"

        with allure.step("Проверка авторизации"):
            if len(driver.window_handles) == 0:
                raise Exception("Session lost before logged in check")

            logged_in = main_page.is_logged_in()
            print(f"Logged in: {logged_in}")
            assert logged_in, "Не авторизован после login"

        with allure.step("Без ингредиентов — цена 0"):
            price = main_page.get_total_price()
            print(f"Price without ingredients: {price}")
            assert price == 0, f"Цена !=0 без ингредиентов (price={price})"

        with allure.step("Кнопка заказ (enabled)"):
            order_btn = main_page.find_element(main_page.locators.ORDER_BUTTON_AUTH, timeout=3)
            assert order_btn is not None, "Кнопка не найдена без ингредиентов"
            print(f"Order button found (enabled)")

        with allure.step("Клик не открывает модалку (negative)"):
            success = main_page.click_order_button()
            print(f"Order click success without ingredients: {success}")
            assert success, "Клик не сработал (button enabled, should click)"

            modal_visible = main_page.is_order_modal_visible()
            print(f"Modal visible without ingredients: {modal_visible}")
            assert not modal_visible, "Модалка открылась без ингредиентов (negative fail — сайт позволяет заказ)"

            # Close modal if opened (cleanup, optional)
            if modal_visible:
                main_page.click_close_modal()
                time.sleep(0.3)

    @allure.title("Тест 7: Drag and drop ингредиентов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_drag_and_drop_ingredients(self, main_page):
        with allure.step("Открытие главной"):
            main_page.open()
            assert main_page.is_main_page_displayed(), "Главная не отображается"

        with allure.step("Добавление булки"):
            main_page.add_ingredient_to_constructor("bun")
            time.sleep(1)  # Short render
            assert main_page.is_ingredient_in_constructor("bun"), "Булка не добавлена"

        with allure.step("Добавление соуса"):
            main_page.add_ingredient_to_constructor("sauce")
            time.sleep(1)
            assert main_page.is_ingredient_in_constructor("sauce"), "Соус не добавлен"

        with allure.step("Добавление начинки"):
            main_page.add_ingredient_to_constructor("filling")
            time.sleep(1)
            assert main_page.is_ingredient_in_constructor("filling"), "Начинка не добавлена"

        with allure.step("Проверка middle slot (не пустой)"):
            # Stable selector for middle elements (exclude bun top/bottom)
            middle_locator = (By.CSS_SELECTOR,
                              ".constructor-element:not(.constructor-element_pos_top):not(.constructor-element_pos_bottom)")
            middle_elements = main_page.find_elements(middle_locator, timeout=5)  # Short timeout
            print(f"Middle elements count: {len(middle_elements)}")
            assert len(middle_elements) > 0, "Middle slot empty after drag (sauce/filling not added)"
            print("Drag and drop OK — ингредиенты в корзине")

    @allure.title("Тест 8: Навигация между секциями ингредиентов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_navigation_between_ingredient_sections(self, driver, main_page, login_page):
        with allure.step("Открытие главной"):
            main_page.open()
            assert main_page.is_main_page_displayed(), "Главная не отображается"

        with allure.step("Клик по секции 'Булки' (default active)"):
            main_page.click_section("buns")
            time.sleep(0.5)  # Tab animation
            assert main_page.is_section_visible("buns"), "Секция 'Булки' не активна после клика"
            print("Buns section active OK")

        with allure.step("Клик по секции 'Соусы'"):
            main_page.click_section("sauces")
            time.sleep(0.5)  # Switch + list load
            assert main_page.is_section_visible("sauces"), "Секция 'Соусы' не активна после клика"
            # Verify: Sauce ingredient found (navigation works)
            sauce_source = main_page.find_element(main_page.locators.SAUCE_INGREDIENT_FIRST, timeout=3)
            assert sauce_source is not None, "Первый соус не найден после switch to sauces"
            print("Sauces section active + ingredient found OK")

        with allure.step("Клик по секции 'Начинки'"):
            main_page.click_section("fillings")
            time.sleep(0.5)
            assert main_page.is_section_visible("fillings"), "Секция 'Начинки' не активна после клика"
            # Verify: Filling ingredient found
            filling_source = main_page.find_element(main_page.locators.FILLING_INGREDIENT_FIRST, timeout=3)
            assert filling_source is not None, "Первая начинка не найдена после switch to fillings"
            print("Fillings section active + ingredient found OK")

        with allure.step("Возврат к 'Булки' (full cycle)"):
            main_page.click_section("buns")
            time.sleep(0.5)
            assert main_page.is_section_visible("buns"), "Возврат к 'Булки' не сработал"
            print("Navigation cycle complete OK")

        print("Навигация между секциями работает — tabs switch + ingredients visible")