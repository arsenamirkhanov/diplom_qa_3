from .base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from utils.constants import Constants
import allure
import time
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

class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderFeedLocators()


    def click_first_order(self):
        # Primary new
        first_locator = (By.CSS_SELECTOR, "ul.OrderFeed_list__OLh59 li:first-child a.OrderHistory_link__1iNby")
        first_order = self.find_element(first_locator, timeout=5)
        if first_order:
            self.click_element(first_locator)
            print("Clicked first order (new)")
            return True
        # Fallback old
        print("New locator failed — fallback old")
        return self.click_element(self.locators.FIRST_ORDER)

    def is_order_modal_visible(self):
        """Проверяет, видно ли модальное окно заказа"""
        try:
            # Более надежная проверка через ожидание
            element = WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "section.Modal_modal_opened__3ISw4"))
            )
            return True
        except TimeoutException:
            return False

    def close_order_modal(self):
        """Закрывает модальное окно заказа"""
        try:
            # Основной способ: кнопка закрытия с правильным классом
            close_btn = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button.Modal_modal__close__TnseK"))
            )
            close_btn.click()
            print("Modal closed using CSS selector")

            # Ждем скрытия модального окна
            WebDriverWait(self.driver, 5).until(
                EC.invisibility_of_element_located((By.CSS_SELECTOR, "section.Modal_modal_opened__3ISw4"))
            )
            return True
        except TimeoutException:
            print("Close button not found. Trying ESC key...")
            try:
                # Резервный способ: ESC
                from selenium.webdriver.common.keys import Keys
                self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
                print("Modal closed via ESC key")

                # Проверяем, что модальное окно скрылось
                WebDriverWait(self.driver, 3).until(
                    EC.invisibility_of_element_located((By.CSS_SELECTOR, "section.Modal_modal_opened__3ISw4"))
                )
                return True
            except Exception as e:
                print(f"ESC also failed: {e}")
                return False

    def get_user_orders(self, timeout=5):
        # Primary new
        orders_locator = (By.CSS_SELECTOR, "ul.OrderFeed_list__OLh59 li.OrderHistory_listItem__2x95r")
        orders = self.find_elements(orders_locator, timeout=timeout)
        if len(orders) > 0:
            print(f"Found {len(orders)} orders (new)")
            return orders
        # Fallback old
        print("New locator failed — fallback old")
        return self.find_elements(self.locators.USER_ORDERS, timeout=timeout)

    def get_first_order_status(self):
        """Возвращает статус первого заказа в ленте"""
        try:
            # Находим первый заказ
            first_order = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "ul.OrderFeed_list__OLh59 li:first-child"))
            )

            # Ищем статус заказа - разные возможные селекторы
            status_selectors = [
                ".OrderHistory_status__2-7qC",  # основной класс статуса
                "[class*='status']",
                "p[style*='color']",  # статус часто имеет цвет (красный/зеленый)
                ".text_type_main-default[style*='color']",
                "//p[contains(@class, 'text_type_main-default') and contains(@style, 'color')]",  # XPath версия
                "//*[contains(text(), 'Выполнен') or contains(text(), 'В обработке') or contains(text(), 'Готовится') or contains(text(), 'Создан') or contains(text(), 'done') or contains(text(), 'pending')]"
            ]

            for selector in status_selectors:
                try:
                    if selector.startswith('//'):
                        status_element = first_order.find_element(By.XPATH, selector)
                    else:
                        status_element = first_order.find_element(By.CSS_SELECTOR, selector)
                    status_text = status_element.text.strip()
                    if status_text and status_text not in ["Сегодня", "Вчера"] and not any(
                            time_indicator in status_text for time_indicator in ["в", "i-GMT"]):
                        print(f"Found status with selector '{selector}': {status_text}")
                        return status_text
                except:
                    continue

            # Если не нашли, попробуем вывести все текстовые элементы для отладки
            all_text_elements = first_order.find_elements(By.CSS_SELECTOR, ".text_type_main-default")
            for elem in all_text_elements:
                text = elem.text.strip()
                if text and text not in ["Сегодня", "Вчера"] and not any(
                        time_indicator in text for time_indicator in ["в", "i-GMT"]):
                    print(f"Potential status element: '{text}'")
                    # Проверим, содержит ли текст ключевые слова статуса
                    status_keywords = ["Выполнен", "done", "pending", "В обработке", "Готовится", "Создан"]
                    if any(keyword in text for keyword in status_keywords):
                        return text

            # Для отладки выведем весь HTML первого заказа
            order_html = first_order.get_attribute('innerHTML')
            print(f"First order HTML for debugging: {order_html[:1000]}...")

            return ""

        except Exception as e:
            print(f"Error getting order status: {e}")
            return ""
    def fill_order_form(self, name, phone):
        """Fill order modal form (name/phone)."""
        try:
            # Добавили: wait для модалки
            self.is_element_visible(self.locators.ORDER_MODAL, timeout=3)
            self.input_text(self.locators.ORDER_FORM_NAME, name)
            self.input_text(self.locators.ORDER_FORM_PHONE, phone)
            print(f"Form filled: {name}, {phone}")
            return True
        except Exception as e:
            print(f"Fill form error: {e}")
            return False

    def submit_order(self):
        """Submit order form."""
        try:
            # Добавили: wait clickable
            self.find_element(self.locators.ORDER_SUBMIT_BUTTON, timeout=3)
            success = self.click_element(self.locators.ORDER_SUBMIT_BUTTON)
            if success:
                print("Order submitted OK")
                time.sleep(2)  # Wait success modal or close
            return success
        except Exception as e:
            print(f"Submit error: {e}")
            return False

    def open(self):
        self.driver.get(Constants.ORDER_FEED_URL)
        time.sleep(3)
        print(f"Opened URL: {self.driver.current_url}")

    def is_order_feed_displayed(self, timeout=5):
        # Primary new
        if self.is_element_visible((By.CSS_SELECTOR, "h1.text_type_main-large"), timeout=timeout):
            print("Feed displayed via h1")
            return True
        # Fallback old
        return self.is_element_visible(self.locators.FEED_CONTAINER, timeout=timeout)


# <-- Закомментировали дубликат (не удаляем, но игнорируем для избежания перезаписи методов)
# class OrderFeedPage(BasePage):
#     def __init__(self, driver):
#         super().__init__(driver)
#         self.locators = OrderFeedLocators()
#
#     def open(self):
#         self.driver.get(Constants.ORDER_FEED_URL)  # /feed
#         time.sleep(2)  # Load
#
#     def is_order_feed_displayed(self, timeout=5):
#         return self.is_element_visible(self.locators.FEED_CONTAINER, timeout=timeout)  # Now with timeout
#
#     def click_first_order(self):
#         first_order = self.find_element(self.locators.FIRST_ORDER, timeout=3)
#         if first_order:
#             self.click_element(self.locators.FIRST_ORDER)
#             return True
#         print("First order not found (no orders)")
#         return False
#
#     def is_order_modal_visible(self, timeout=3):
#         return self.is_element_visible(self.locators.ORDER_MODAL, timeout=timeout)  # With timeout
#
#     def close_order_modal(self):
#         self.click_element(self.locators.MODAL_CLOSE)
#         time.sleep(0.5)
#
#     def get_user_orders(self, timeout=5):
#         try:
#             orders = self.find_elements(self.locators.USER_ORDERS, timeout=timeout)
#             print(f"Found {len(orders)} orders")
#             return orders
#         except TimeoutException:
#             print("No orders found")
#             return []
#
#     def get_first_order_status(self):
#         first_order = self.find_element(self.locators.FIRST_ORDER, timeout=3)
#         if first_order:
#             status_el = first_order.find_element(self.locators.ORDER_STATUS)
#             return status_el.text
#         return ""

    def get_order_status_from_modal(self):
        """Получает статус заказа из модального окна"""
        try:
            # Открываем первый заказ
            self.click_first_order()
            time.sleep(2)

            # Ищем статус в модальном окне
            status_selectors = [
                "p[style*='color']",  # статус часто имеет цвет
                ".text_type_main-default[style*='color']",
                "//p[contains(@style, 'color') and contains(@class, 'text_type_main-default')]"
            ]

            for selector in status_selectors:
                try:
                    if selector.startswith('//'):
                        status_element = self.driver.find_element(By.XPATH, selector)
                    else:
                        status_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    status_text = status_element.text.strip()
                    if status_text:
                        print(f"Found status in modal: {status_text}")
                        # Закрываем модальное окно
                        self.close_order_modal()
                        return status_text
                except:
                    continue

            # Закрываем модальное окно
            self.close_order_modal()
            return ""

        except Exception as e:
            print(f"Error getting status from modal: {e}")
            # Пытаемся закрыть модальное окно в случае ошибки
            try:
                self.close_order_modal()
            except:
                pass
            return ""

    def get_order_number_from_modal(self):
        """Получает номер заказа из модального окна, дожидаясь реального номера"""
        try:
            # Ждем появления модального окна
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//h2[contains(@class, 'text_type_digits-large')]"))
            )

            print("Ожидаем обработки заказа на сервере...")

            # Сначала проверяем, есть ли анимация загрузки
            try:
                loading_animation = self.driver.find_element(By.XPATH,
                                                             "//img[contains(@src, 'tick') or contains(@alt, 'animation')]")
                print("Обнаружена анимация загрузки, ждем ее завершения...")
                # Ждем, пока анимация не исчезнет или не сменится на результат
                WebDriverWait(self.driver, 30).until(
                    EC.invisibility_of_element_located(
                        (By.XPATH, "//img[contains(@src, 'tick') or contains(@alt, 'animation')]"))
                )
                print("Анимация загрузки завершилась")
            except:
                print("Анимация загрузки не найдена или уже завершилась")

            # Теперь ждем обновления номера заказа
            start_time = time.time()
            timeout = 30  # 30 секунд максимум

            while time.time() - start_time < timeout:
                # Получаем текущий номер заказа
                order_number_element = self.driver.find_element(By.XPATH,
                                                                "//h2[contains(@class, 'text_type_digits-large')]")
                current_number = order_number_element.text.strip()

                # Проверяем, обновился ли номер (не 9999 и не пустой)
                if current_number != "9999" and current_number and len(current_number) > 3:
                    print(f"Реальный номер заказа получен: {current_number}")
                    return current_number

                # Если номер еще не обновился, ждем 2 секунды и проверяем снова
                print(f"Текущий номер: {current_number}, ждем обновления...")
                time.sleep(2)

            # Если вышли из цикла по таймауту
            order_number_element = self.driver.find_element(By.XPATH,
                                                            "//h2[contains(@class, 'text_type_digits-large')]")
            final_number = order_number_element.text.strip()
            print(f"Таймаут ожидания. Финальный номер: {final_number}")
            return final_number

        except Exception as e:
            print(f"Ошибка при получении номера заказа: {e}")
            try:
                order_number_element = self.driver.find_element(By.XPATH,
                                                                "//h2[contains(@class, 'text_type_digits-large')]")
                current_number = order_number_element.text.strip()
                print(f"Получен номер: {current_number}")
                return current_number
            except:
                return None

    def check_order_in_progress(self, order_number):
        """Проверяет, что заказ отображается в разделе 'В работе'"""
        try:
            # Ждем появления раздела "В работе"
            in_progress_section = WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.XPATH, "//section[contains(., 'В работе')]"))
            )

            # Ждем появления заказа в разделе "В работе"
            def is_order_in_progress(driver):
                try:
                    order_elements = in_progress_section.find_elements(By.XPATH,
                                                                       f".//*[contains(text(), '{order_number}')]")
                    return len(order_elements) > 0
                except:
                    return False

            # Ждем до 30 секунд появления заказа
            WebDriverWait(self.driver, 3).until(is_order_in_progress)
            print(f"Заказ {order_number} найден в разделе 'В работе'")
            return True

        except TimeoutException:
            print(f"Заказ {order_number} не найден в разделе 'В работе' в течение 30 секунд")
            # Для отладки выведем содержимое раздела
            try:
                print("Содержимое раздела 'В работе':", in_progress_section.text)
            except:
                print("Не удалось получить содержимое раздела")
            return False

    def get_total_orders_count(self):
        """Получает общее количество заказов за все время"""
        try:
            total_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, "//p[contains(., 'Выполнено за все время:')]//following-sibling::p"))
            )
            return int(total_element.text)
        except:
            return 0

    def get_today_orders_count(self):
        """Получает количество заказов за сегодня"""
        try:
            # Ищем элемент с счетчиком за сегодня
            today_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH,
                                                "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p[contains(@class, 'digits')]"))
            )
            return int(today_element.text)
        except:
            return 0

    def check_order_in_feed(self, order_number):
        """Проверяет, что заказ отображается в ленте заказов"""
        try:
            # Ищем заказ по номеру во всей ленте
            order_elements = WebDriverWait(self.driver, 15).until(
                EC.presence_of_all_elements_located((By.XPATH, f"//*[contains(text(), '{order_number}')]"))
            )
            return len(order_elements) > 0
        except TimeoutException:
            print(f"Заказ {order_number} не найден в ленте")
            return False