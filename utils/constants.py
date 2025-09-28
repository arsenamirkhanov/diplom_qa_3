
import time  # Для динамического email
class Constants:
        BASE_URL = "https://stellarburgers.nomoreparties.site"
        TEST_EMAIL = "meowmeow12@ya.ru"
        TEST_PASSWORD = "hciweubBIb1!"
        TEST_NAME = "Test User"
        DEFAULT_TIMEOUT = 3
        TEST_EMAIL_NEW = f"test_register_{int(time.time())}@ya.ru"
        TEST_NAME_NEW = "New User"
        TEST_PASSWORD_NEW = "12345678"
        MAIN_URL = f"{BASE_URL}/"
        LOGIN_URL = f"{BASE_URL}/login"
        REGISTER_URL = f"{BASE_URL}/register"
        FORGOT_URL = f"{BASE_URL}/forgot-password"  # Fixed
        PROFILE_URL = f"{BASE_URL}/account/profile"
        ORDER_HISTORY_URL = f"{BASE_URL}/account/order-history"
        ORDER_FEED_URL = f"{BASE_URL}/feed"
        TEST_CODE = "123456"
        TEST_NEW_PASSWORD = "newpass123"
        TEST_ORDER_ID = "9999"
