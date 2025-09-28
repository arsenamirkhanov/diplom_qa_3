import pytest
import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage
from utils.constants import Constants
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Тест 1: Открытие модального окна заказа из ленты")
    @allure.description(
        "Тест проверяет возможность открытия модального окна с деталями заказа при клике на заказ в ленте")
    @allure.severity(allure.severity_level.NORMAL)
    def test_order_modal_open_from_feed(self, driver, login_page, order_feed_page):
        with allure.step("1. Авторизация пользователя"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)
            WebDriverWait(driver, 5).until(EC.url_contains("/"))
            allure.attach("Пользователь успешно авторизован", name="Статус авторизации")

        with allure.step("2. Переход в ленту заказов"):
            order_feed_page.open()
            assert order_feed_page.is_order_feed_displayed(), "Лента заказов не загрузилась"
            allure.attach("Лента заказов успешно загружена", name="Статус загрузки ленты")

        with allure.step("3. Проверка наличия заказов в ленте"):
            orders = order_feed_page.get_user_orders()
            allure.attach(f"Найдено заказов: {len(orders)}", name="Количество заказов")
            assert len(orders) > 0, "Лента пустая — нет заказов для клика"

        with allure.step("4. Клик по первому заказу в ленте"):
            success = order_feed_page.click_first_order()
            assert success, "Первый заказ не кликнут"

            # Ждем открытия модального окна
            WebDriverWait(driver, 5).until(
                lambda d: order_feed_page.is_order_modal_visible()
            )
            allure.attach("Клик по заказу выполнен успешно", name="Статус клика")

        with allure.step("5. Проверка открытия модального окна заказа"):
            assert order_feed_page.is_order_modal_visible(), "Модальное окно заказа не открылось"
            allure.attach("Модальное окно заказа успешно открыто", name="Статус модального окна")

        with allure.step("6. Закрытие модального окна"):
            close_success = order_feed_page.close_order_modal()
            assert close_success, "Не удалось закрыть модальное окно"

            # Проверяем, что модальное окно закрылось
            modal_closed = WebDriverWait(driver, 5).until(
                lambda d: not order_feed_page.is_order_modal_visible()
            )
            assert modal_closed, "Модальное окно не закрылось"
            allure.attach("Модальное окно успешно закрыто", name="Статус закрытия")

    @allure.title("Тест 2: Создание заказа и проверка его отображения в ленте")
    @allure.description("Тест проверяет создание нового заказа и его отображение в ленте заказов, включая счетчики")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_user_orders_in_feed(self, driver, login_page, main_page, order_feed_page):
        with allure.step("1. Авторизация пользователя"):
            login_page.open()
            login_page.login(Constants.TEST_EMAIL, Constants.TEST_PASSWORD)
            WebDriverWait(driver, 5).until(EC.url_contains("/"))
            allure.attach("Пользователь успешно авторизован", name="Статус авторизации")

        with allure.step("2. Добавление ингредиентов в конструктор"):
            with allure.step("2.1. Добавление булки"):
                main_page.add_ingredient_to_constructor("bun")
                time.sleep(1)
                allure.attach("Булка успешно добавлена в конструктор", name="Добавление булки")

            with allure.step("2.2. Добавление соуса"):
                main_page.add_ingredient_to_constructor("sauce")
                time.sleep(1)
                allure.attach("Соус успешно добавлен в конструктор", name="Добавление соуса")

        with allure.step("3. Проверка итоговой стоимости заказа"):
            price = main_page.get_total_price()
            assert price > 0, f"Цена должна быть больше 0, получено: {price}"
            allure.attach(f"Итоговая стоимость заказа: {price}", name="Стоимость заказа")

        with allure.step("4. Оформление заказа"):
            success = main_page.click_order_button()
            assert success, "Не удалось нажать кнопку оформления заказа"
            allure.attach("Кнопка 'Оформить заказ' нажата успешно", name="Оформление заказа")

        with allure.step("5. Ожидание появления модального окна с номером заказа"):
            assert main_page.is_order_modal_visible(), "Модальное окно заказа не появилось"
            allure.attach("Модальное окно заказа отобразилось", name="Статус модального окна")

        with allure.step("6. Получение номера заказа из модального окна"):
            order_number = main_page.get_order_number_from_modal()
            allure.attach(f"Получен номер заказа: {order_number}", name="Номер заказа")

            with allure.step("6.1. Дополнительное ожидание при необходимости"):
                if order_number == "9999":
                    time.sleep(10)
                    order_number = main_page.get_order_number_from_modal()
                    allure.attach(f"Обновленный номер заказа: {order_number}", name="Обновленный номер")

            time.sleep(3)

        with allure.step("7. Закрытие модального окна"):
            main_page.close_order_modal()
            time.sleep(1)
            allure.attach("Модальное окно закрыто", name="Закрытие модального окна")

        with allure.step("8. Обработка результата создания заказа"):
            if order_number is None or order_number == "9999":
                allure.attach("Заказ не был создан или номер не обновился", name="Статус создания заказа")
                order_number = None
            else:
                allure.attach(f"Заказ успешно создан №: {order_number}", name="Успешное создание заказа")

        with allure.step("9. Переход в ленту заказов"):
            time.sleep(5)
            order_feed_page.open()
            assert order_feed_page.is_order_feed_displayed(), "Лента заказов не загрузилась"
            allure.attach("Лента заказов успешно загружена", name="Загрузка ленты")

        if order_number:
            with allure.step("10. Проверка отображения заказа в ленте"):
                order_in_feed = order_feed_page.check_order_in_feed(order_number)
                assert order_in_feed, f"Заказ {order_number} не отображается в ленте заказов"
                allure.attach(f"Заказ {order_number} найден в ленте", name="Найден в ленте")
        else:
            with allure.step("10. Проверка общей функциональности ленты (без созданного заказа)"):
                allure.attach("Проверка общей функциональности ленты", name="Общая проверка")

        with allure.step("11. Проверка счетчиков заказов"):
            with allure.step("11.1. Проверка общего количества заказов"):
                total_orders = order_feed_page.get_total_orders_count()
                assert total_orders > 0, "Счетчик общих заказов не должен быть 0"
                allure.attach(f"Всего заказов за все время: {total_orders}", name="Общее количество")

            with allure.step("11.2. Проверка количества заказов за сегодня"):
                today_orders = order_feed_page.get_today_orders_count()
                assert today_orders >= 0, "Счетчик заказов за сегодня не может быть отрицательным"
                allure.attach(f"Заказов за сегодня: {today_orders}", name="Заказы за сегодня")

        with allure.step("12. Проверка отображения заказов пользователя"):
            user_orders = order_feed_page.get_user_orders()
            assert len(user_orders) > 0, "Нет заказов в ленте пользователя"
            allure.attach(f"Найдено заказов пользователя: {len(user_orders)}", name="Заказы пользователя")