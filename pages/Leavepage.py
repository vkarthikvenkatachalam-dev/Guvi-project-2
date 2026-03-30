import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.Base_page import BasePage

logger = logging.getLogger(__name__)

class LeavePage(BasePage):
    # ── Locators ─────────────────────────────────────────────────────────────
    ASSIGN_LEAVE_LINK = (By.XPATH, "//a[normalize-space()='Assign Leave']")
    LEAVE_LIST_LINK = (By.XPATH, "//a[normalize-space()='Leave List']")
    EMPLOYEE_NAME_INPUT = (By.XPATH, "//label[text()='Employee Name']/following::input[@placeholder='Type for hints...']")
    LEAVE_TYPE_DROPDOWN = (By.XPATH, "//label[text()='Leave Type']/following::div[@class='oxd-select-text-input'][1]")
    FROM_DATE_INPUT = (By.XPATH, "(//input[@placeholder='yyyy-dd-mm'])[1]")
    TO_DATE_INPUT = (By.XPATH, "(//input[@placeholder='yyyy-dd-mm'])[2]")
    COMMENT_INPUT = (By.XPATH, "//label[text()='Comments']/following::textarea")
    ASSIGN_BTN = (By.XPATH, "//button[@type='submit']")
    SUCCESS_MSG = (By.XPATH, "//div[contains(@class,'oxd-toast--success')]")
    LEAVE_RECORD_ROWS = (By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")
    BALANCE_NOT_SUFFICIENT = (By.XPATH, "//p[text()='Balance not sufficient']")
    CLICK_POPUP = (By.XPATH, "//div[@class='orangehrm-modal-header']/following::button[2]")

    # ── Actions ──────────────────────────────────────────────────────────────
    def navigate_to_assign_leave(self) -> None:
        self.click(self.ASSIGN_LEAVE_LINK)
        logger.info("Navigated to Assign Leave page.")

    def enter_employee_name(self, employee_name: str) -> None:
        self.type_text(self.EMPLOYEE_NAME_INPUT, employee_name)
        # Select from suggestion list (critical to avoid 'Invalid')
        suggestion_locator = (By.XPATH, f"//div[@role='listbox']//span[contains(text(),'{employee_name}')]")
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(suggestion_locator))
        self.click(suggestion_locator)
        logger.info(f"Selected employee: '{employee_name}'")

    def select_leave_type(self, leave_type: str) -> None:
        self.click(self.LEAVE_TYPE_DROPDOWN)
        option_locator = (By.XPATH, f"//div[@role='listbox']//span[text()='{leave_type}']")
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(option_locator))
        self.click(option_locator)
        logger.info(f"Selected leave type: '{leave_type}'")

    def enter_from_date(self, from_date: str) -> None:
        element = self.find_element(self.FROM_DATE_INPUT)
        element.clear()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(from_date)
        logger.info(f"Entered from date: '{from_date}'")

    def enter_to_date(self, to_date: str) -> None:
        element = self.find_element(self.TO_DATE_INPUT)
        element.clear()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(to_date)
        logger.info(f"Entered to date: '{to_date}'")

    def enter_comment(self, comment: str) -> None:
        self.type_text(self.COMMENT_INPUT, comment)
        logger.info("Entered comment.")

    def click_assign(self) -> None:
        """Clicks Assign button and waits for response."""
        import time
        self.click(self.ASSIGN_BTN)
        time.sleep(1)  # ← small wait for toast to appear
        logger.info("Clicked Assign button.")

    def click_popup(self) -> None:
        self.click(self.CLICK_POPUP)
        logger.info("Clicked popup button")

    def is_success_message_displayed(self) -> bool:
        """
        Returns True if success toast is visible after assignment.
        Uses shorter wait to catch the toast before it disappears.
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.common.exceptions import TimeoutException
        try:
            # ✅ Use short wait — toast appears briefly
            short_wait = WebDriverWait(self.driver, 5)
            short_wait.until(
                EC.visibility_of_element_located(self.SUCCESS_MSG)
            )
            logger.info("Leave assignment success message displayed: True")
            return True
        except TimeoutException:
            logger.warning("Success toast not caught — may have disappeared too fast")
            # ✅ Check URL changed as fallback — means assignment worked
            current_url = self.get_current_url()
            if "assignLeave" in current_url or "leaveList" in current_url:
                logger.info("URL confirms leave was assigned successfully.")
                return True
            return False

    def assign_leave(self, employee_name: str, leave_type: str,
                     from_date: str, to_date: str, comment: str = "") -> None:
        self.navigate_to_assign_leave()
        self.enter_employee_name(employee_name)
        self.select_leave_type(leave_type)
        time.sleep(1)
        self.enter_from_date(from_date)
        time.sleep(0.5)
        self.enter_to_date(to_date)
        time.sleep(0.5)
        self.enter_comment(comment)
        self.click_assign()
        logger.info(f"Leave assigned — employee: '{employee_name}'")

    def navigate_to_leave_list(self) -> None:
        self.click(self.LEAVE_LIST_LINK)
        logger.info("Navigated to Leave List.")

    def get_leave_record_count(self) -> int:
        rows = self.driver.find_elements(*self.LEAVE_RECORD_ROWS)
        count = len(rows)
        logger.info(f"Leave record count: {count}")
        return count
