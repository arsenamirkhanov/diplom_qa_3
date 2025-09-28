from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains  # Для visible click
import time
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)  # 5s explicit (balance speed/stability)

    def go_to_url(self, url):
        self.driver.get(url)

    def wait_for_loading(self):
        time.sleep(1)

    def find_element(self, locator, timeout=5):
        """Safe find: handle session lost (no crash on window_handles)."""
        # Добавили: динамический wait с timeout
        local_wait = WebDriverWait(self.driver, timeout)
        try:
            # Safe session check (avoid ConnectionRefused)
            if not hasattr(self.driver, 'session_id') or not self.driver.session_id:
                print("Session invalid (no session_id) — return None")
                return None
            # Safe window_handles (try short, no full execute if lost)
            try:
                windows = self.driver.window_handles
            except (WebDriverException, ConnectionRefusedError):
                print("Window_handles failed (session lost) — return None")
                return None
            if len(windows) == 0:
                print("No windows — return None")
                return None

            element = local_wait.until(EC.presence_of_element_located(locator))
            return element
        except (TimeoutException, WebDriverException) as e:
            print(f"Find {locator} timeout/session error: {e} — return None")
            # Soft refresh if possible
            try:
                self.driver.refresh()
                time.sleep(1)
                return local_wait.until(EC.presence_of_element_located(locator))
            except:
                return None

    def find_elements(self, locator, timeout=None):
        """Find multiple elements (list)."""
        if timeout is None:
            timeout = 10
        # Добавили: динамический wait
        local_wait = WebDriverWait(self.driver, timeout)
        try:
            if len(self.driver.window_handles) == 0:
                print("No windows — return []")
                return []

            elements = local_wait.until(EC.presence_of_all_elements_located(locator))
            print(f"Find elements {locator} OK ({len(elements)} found)")
            return elements
        except TimeoutException:
            print(f"Find elements {locator} timeout ({timeout}s) — return []")
            return []
        except Exception as e:
            print(f"Find elements {locator} error: {e} — return []")
            return []

    def is_element_visible(self, locator, timeout=None):  # <-- Добавили: timeout param (fallback на 5s)
        if timeout is None:
            timeout = 5
        local_wait = WebDriverWait(self.driver, timeout)
        element = self.find_element(locator, timeout=timeout)
        if element:
            try:
                # Добавили: wait visible explicitly
                local_wait.until(EC.visibility_of(element))
                return element.is_displayed()
            except:
                return False
        return False

    from selenium.webdriver.common.action_chains import ActionChains  # Добавьте импорт, если нет

    def click_element(self, locator):
        element = self.find_element(locator)
        if element:
            try:
                # Scroll
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                time.sleep(0.5)

                # Visible click: ActionChains (hover + click, как человек)
                actions = ActionChains(self.driver)
                actions.move_to_element(element).pause(0.5).click().perform()  # Hover 0.5s + click
                print(f"Visible click on {locator} OK")
                return True
            except Exception as e:
                print(f"Normal click error: {e} — JS fallback")
                try:
                    self.driver.execute_script("arguments[0].click();", element)
                    print(f"JS click on {locator} OK")
                    return True
                except:
                    print(f"JS click failed for {locator}")
                    return False
        print(f"Click element {locator} not found — skip")
        return False

    def input_text(self, locator, text):
        element = self.find_element(locator)
        if element:
            try:
                element.clear()
                element.send_keys(text)
                return True
            except Exception as e:
                print(f"Input error: {e}")
                return False
        print(f"Input {locator} not found — skip")
        return False

    def is_error_visible(self):
        return self.is_element_visible((By.CSS_SELECTOR, ".input__error, .text_color_error"))

    def get_error_text(self):
        element = self.find_element((By.CSS_SELECTOR, ".input__error"))
        return element.text if element else ""

    # Safe screenshot
    def save_screenshot(self, name="screenshot"):
        try:
            if self.driver.session_id:
                screenshot = self.driver.get_screenshot_as_png()
                allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            print(f"Screenshot failed: {e}")

    def get_current_url(self):
        """Get current URL safely."""
        try:
            return self.driver.current_url
        except:
            print("Cannot get current URL")
            return ""

    def get_text(self, locator):
        """Get text from element safely."""
        element = self.find_element(locator)
        if element:
            try:
                return element.text
            except Exception as e:
                print(f"Get text error: {e} — return ''")
                return ""
        return ""