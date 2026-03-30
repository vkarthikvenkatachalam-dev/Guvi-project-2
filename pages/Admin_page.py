import logging
from selenium.webdriver.common.by import By
from pages.Base_page import BasePage


logger = logging.getLogger(__name__)

class AdminPage(BasePage):

    SEARCH_USERNAME = (By.XPATH,"//label[text()='Username']/following::input[1]")
    SEARCH_BTN = (By.XPATH,"//button[@type='submit']")
    # FIX: use contains(@class) so it matches both the main table and the card-table variant
    USER_RECORD_ROWS = (By.XPATH,"//div[contains(@class,'oxd-table-body')]//div[@role='row']")
    NO_RECORDS_FOUND = (By.XPATH,"//span[text()='No Records Found']")
    ADD_USER_BTN = (By.XPATH,"//i[@class='oxd-icon bi-plus oxd-button-icon']")
    USER_ROLE_DROPDOWN = (By.XPATH, "//label[text()='User Role']/following::div[@class='oxd-select-text-input'][1]")
    EMPLOYEE_NAME_INPUT = (By.XPATH,"//label[text()='Employee Name']/following::input")
    STATUS_DROPDOWN = (By.XPATH,"//label[text()='Status']/following::div[@class='oxd-select-text-input'][1]")
    NEW_USER = (By.XPATH,"//label[text()='Username']/following::input[1]")
    NEW_PASSWORD = (By.XPATH,"//label[text()='Password']/following::input[1]")
    CONFIRM_PASSWORD = (By.XPATH,"//label[text()='Confirm Password']/following::input[1]")
    SAVE_BTN = (By.XPATH,"//button[@type='submit']")
    SUCCESS_MSG = (By.XPATH,"//div[contains(@class,'oxd-toast--success')]")

    def click_add_user(self) -> None:
        self.click(self.ADD_USER_BTN)
        logger.info("Clicked add user")

    def select_user_role(self, role: str) -> None:
        self.click(self.USER_ROLE_DROPDOWN)
        option_locator = (By.XPATH,f"//div[@role='listbox']//span[text()='{role}']")
        self.click(option_locator)
        logger.info(f"Selected user role: {role}")

    def enter_employee_name(self,name: str) -> None:
        self.type_text(self.EMPLOYEE_NAME_INPUT, name)
        suggested_locator = (By.XPATH,f"//div[@role='listbox']//span[contains(text(),'{name}')]")
        self.click(suggested_locator)
        logger.info(f"select employee from autocomplete: '{name}'")

    def select_status(self,status:str) -> None:
        self.click(self.STATUS_DROPDOWN)
        option_locator = (By.XPATH, f"//div[@role='listbox']//span[text()='{status}']")
        self.click(option_locator)
        logger.info(f"selected status: '{status}'")

    def enter_new_username(self,username: str) -> None:
        self.type_text(self.NEW_USER, username)
        logger.info(f"Entered new username: '{username}'")

    def enter_password(self,password: str) -> None:
        self.type_text(self.NEW_PASSWORD, password)

    def enter_confirm_password(self, password: str) -> None:
        self.type_text(self.CONFIRM_PASSWORD, password)

    def click_save(self) ->None:
        self.click(self.SAVE_BTN)
        logger.info("Clicked save on add new user form")

    def is_success_toast_displayed(self) -> bool:
        result = self.is_displayed(self.SUCCESS_MSG)
        logger.info(f"User create success message displayed: '{result}'")
        return result

    def create_user(self,role: str,employee_name: str,status: str,username:str,password:str) -> None:
        self.click_add_user()
        self.select_user_role(role)
        self.enter_employee_name(employee_name)
        self.select_status(status)
        self.enter_new_username(username)
        self.enter_password(password)
        self.enter_confirm_password(password)
        self.click_save()
        logger.info(f"New user creation submitted — username: '{username}', role: '{role}'")

    def search_user(self,username:str) -> None:
        self.type_text(self.SEARCH_USERNAME,username)
        self.click(self.SEARCH_BTN)
        logger.info(f"search for user: '{username}'")

    def is_user_found_in_list(self, username: str) -> bool:
        try:
            # FIX: use contains(@class) to match the table body regardless of extra CSS classes,
            # and normalize-space() to guard against surrounding whitespace in the cell text
            user_cell = (
                By.XPATH,
                f"//div[contains(@class,'oxd-table-body')]"
                f"//div[@role='row']"
                f"//div[normalize-space(text())='{username}']"
            )
            found = self.is_displayed(user_cell)
            logger.info(f"User '{username}' is found in list: '{found}'")
            return found
        except Exception:
            logger.warning(f"Exception while checking for user '{username}' in list.")
            return False

    def is_no_records_found(self) -> bool:
        return self.is_displayed(self.NO_RECORDS_FOUND)
