from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.config_loader import Config
from pages.Base_page import BasePage, logger

class LoginPage(BasePage):
    LOGO = (By.XPATH,"//img[@alt='company-branding']")
    USERNAME = (By.XPATH,"//input[@placeholder='Username']")
    PASSWORD = (By.XPATH,"//input[@placeholder='Password']")
    LOGIN_BTN = (By.XPATH,"//button[@type='submit']")
    ERROR_MESSAGE = (By.XPATH,"//p[text()='Invalid credentials']")

    FORGOT_PASSWORD_LINK = (By.XPATH,"//p[text()='Forgot your password? ']")
    RESET_USERNAME = (By.XPATH,"//input[@name='username']")   # fixed locator
    RESET_SUBMIT_BTN = (By.XPATH,"//button[text()=' Reset Password ']")
    RESET_CONFIRMATION_TXT = (By.XPATH,"//p[contains(text(),'Reset Password link sent')]")

    def open_login_page(self) -> None:
        self.open(Config.App.FULL_URL)
        WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.USERNAME)
        )
        logger.info("Opened OrangeHRM login page and username field is ready")


    def is_page_loaded(self) -> bool:
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.LOGO)
            )
            return True
        except Exception:
            return False

    def is_username_field_visible(self) -> bool:
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.USERNAME)
            )
            return True
        except Exception:
            return False

    def is_password_field_visible(self) -> bool:
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.PASSWORD)
            )
            return True
        except Exception:
            return False

    def is_username_field_enabled(self) -> bool:
        return self.find_element(self.USERNAME).is_enabled()

    def is_password_field_enabled(self) -> bool:
        return self.find_element(self.PASSWORD).is_enabled()

    def enter_username(self, username: str) -> None:
        self.type_text(self.USERNAME, username)

    def enter_password(self, password: str) -> None:
        self.type_text(self.PASSWORD, password)

    def click_login_button(self) -> None:
        self.click(self.LOGIN_BTN)
        logger.info("Login button clicked")

    def login(self, username: str, password: str) -> None:
        logger.info(f"Attempting login with username: '{username}'")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def is_error_message_displayed(self) -> bool:
        return self.is_displayed(self.ERROR_MESSAGE)

    def get_error_message_text(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def click_forgot_password(self) -> None:
        self.click(self.FORGOT_PASSWORD_LINK)
        logger.info("Clicked 'Forgot your password?' link.")

    def submit_reset_request(self, username: str) -> None:
        self.type_text(self.RESET_USERNAME, username)
        self.click(self.RESET_SUBMIT_BTN)
        logger.info(f"Password reset request submitted for: '{username}'")

    def is_reset_confirmation_displayed(self) -> bool:
        return self.is_displayed(self.RESET_CONFIRMATION_TXT)