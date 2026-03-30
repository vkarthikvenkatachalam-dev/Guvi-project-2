import logging

from selenium.webdriver.common.by import By

from pages.Base_page import BasePage

logger = logging.getLogger(__name__)

class ClaimPage(BasePage):

    SUBMIT_CLAIM_LINK =(By.XPATH, "//a[text()='Submit Claim']")
    MY_CLAIMS_LINK = (By.XPATH,"//a[text()='My Claims']")
    EVENT_DROPDOWN = (By.XPATH, "//label[text()='Event']/following::div[@class='oxd-select-text-input'][1]")
    CURRENCY_DROPDOWN =(By.XPATH, "//label[text()='Currency']/following::div[@class='oxd-select-text-input']")
    REMARKS_INPUT = (By.XPATH,"//label[text()='Remarks']/following::textarea")
    CREATE_BTN = (By.XPATH,"//button[@type='submit']")
    SUCCESS_MSG = (By.XPATH,"//div[contains(@class,'oxd-toast--success')]")
    CLAIM_RECORD_ROW = (By.XPATH,"//div[@class='oxd-table-body']//div[@role='row']")

    def navigate_to_submit_claim(self) -> None:
        self.click(self.SUBMIT_CLAIM_LINK)
        logger.info("Navigated to submit claim page")

    def select_event(self,event_name: str) ->None:
        self.click(self.EVENT_DROPDOWN)
        option_locator = (By.XPATH , f"//div[@role='listbox']//span[text()='{event_name}']")
        self.click(option_locator)
        logger.info(f"Selected claim event: {event_name}")

    def select_currency(self,currency: str) ->None:
        self.click(self.CURRENCY_DROPDOWN)
        option_locator = (By.XPATH, f"//div[@role='listbox']//span[contains(text(),'{currency}')]")
        self.click(option_locator)
        logger.info(f"Selected currency: {currency}")

    def enter_remarks(self,remarks:str) ->None:
        self.type_text(self.REMARKS_INPUT,remarks)
        logger.info("Entered claim remarks.")

    def click_create(self) -> None:
        self.click(self.CREATE_BTN)
        logger.info("Clicked Create button on Submit Claim form.")

    def is_success_message_displayed(self) -> bool:
        result = self.is_displayed(self.SUCCESS_MSG)
        logger.info(f"Claim submission success toast displayed: {result}")
        return result

    def submit_claim(self, event_name: str, currency: str,
                     remarks: str = "") -> None:
        self.navigate_to_submit_claim()
        self.select_event(event_name)
        self.select_currency(currency)
        if remarks:
            self.enter_remarks(remarks)
        self.click_create()
        logger.info(
            f"Claim submitted — event: '{event_name}', currency: '{currency}'"
        )

    def navigate_to_my_claims(self) -> None:
        self.click(self.MY_CLAIMS_LINK)
        logger.info("Navigated to My Claims page.")

    def get_claim_row_count(self) -> int:
        rows = self.driver.find_elements(*self.CLAIM_RECORD_ROW)
        count = len(rows)
        logger.info(f"My Claims record count: {count}")
        return count

