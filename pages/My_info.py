import logging

from selenium.webdriver.common.by import By

from pages.Base_page import BasePage

logger = logging.getLogger(__name__)

class MyInfoPage(BasePage):

    SUBMENU_PERSONAL_DETAILS = (By.XPATH,"//a[text()='Personal Details']")
    SUBMENU_CONTACT_DETAILS =(By.XPATH,"//a[text()='Contact Details']")
    SUBMENU_EMERGENCY_CONTACTS =(By.XPATH,"//a[text()='Emergency Contacts']")
    SUBMENU_DEPENDENTS = (By.XPATH, "//a[text()='Dependents']")
    SUBMENU_IMMIGRATION = (By.XPATH, "//a[text()='Immigration']")
    SUBMENU_JOB = (By.XPATH, "//a[text()='Job']")
    SUBMENU_SALARY = (By.XPATH, "//a[text()='Salary']")
    SUBMENU_REPORT_TO = (By.XPATH, "//a[text()='Report-to']")
    SUBMENU_QUALIFICATIONS = (By.XPATH, "//a[text()='Qualifications']")
    SUBMENU_MEMBERSHIPS = (By.XPATH, "//a[text()='Memberships']")

    SUBMENU_LOCATORS = {
        "Personal Details":   SUBMENU_PERSONAL_DETAILS,
        "Contact Details":    SUBMENU_CONTACT_DETAILS,
        "Emergency Contacts": SUBMENU_EMERGENCY_CONTACTS,
        "Dependents":         SUBMENU_DEPENDENTS,
        "Immigration":        SUBMENU_IMMIGRATION,
        "Job":                SUBMENU_JOB,
        "Salary":             SUBMENU_SALARY,
        "Report-to":          SUBMENU_REPORT_TO,
        "Qualifications":     SUBMENU_QUALIFICATIONS,
        "Memberships":        SUBMENU_MEMBERSHIPS,
    }

    def is_submenu_visible(self, submenu_name: str) -> bool:
        locator = self.SUBMENU_LOCATORS.get(submenu_name)
        if not locator:
            logger.warning(f"No locator defined for sub-menu: '{submenu_name}'")
            return False
        result = self.is_displayed(locator)
        logger.info(f"Sub-menu '{submenu_name}' visible: {result}")
        return result

    def click_submenu(self,submenu_name: str) -> None:
        locator = self.SUBMENU_LOCATORS.get(submenu_name)
        if not locator:
            raise ValueError(f"Unknown submenu: '{submenu_name}"
                             f"Available {list(self.SUBMENU_LOCATORS.keys())}")
        self.click(locator)
        logger.info(f"clicked my info menu: '{submenu_name}'")

    def get_all_visible_submenus(self) -> list:
        visible = [name for name,locator in self.SUBMENU_LOCATORS.items() if self.is_displayed(locator)]
        logger.info(f"Visible sub-menus: {visible}")
        return visible

