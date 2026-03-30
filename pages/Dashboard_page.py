import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from typing import List
from pages.Base_page import BasePage

logger = logging.getLogger(__name__)

class DashboardPage(BasePage):

  DASHBOARD_HEADER = (By.XPATH,"//h6[text()='Dashboard']")
  LOGOUT_DROPDOWN = (By.XPATH,"//li[@class='oxd-userdropdown']")
  LOGOUT_LINK = (By.XPATH,"//a[text()='Logout']")
  NAV_MENU_ITEMS = (By.XPATH,"//ul[@class='oxd-main-menu']//li//span")

# individual menu items

  MENU_ADMIN = (By.XPATH,"//span[normalize-space(.)='Admin']")
  MENU_PIM = (By.XPATH,"//span[normalize-space(.)='PIM']")
  MENU_LEAVE = (By.XPATH,"//span[normalize-space(.)='Leave']")
  MENU_TIME = (By.XPATH,"//span[normalize-space(.)='Time']")
  MENU_RECRUITMENT = (By.XPATH,"//span[normalize-space(.)='Recruitment']")
  MENU_MY_INFO = (By.XPATH,"//span[normalize-space(.)='My Info']")
  MENU_PERFORMANCE = (By.XPATH,"//span[normalize-space(.)='Performance']")
  MENU_DASHBOARD = (By.XPATH,"//span[normalize-space(.)='Dashboard']")
  MENU_CLAIM =(By.XPATH,"//span[normalize-space(.)='Claim']")

  _MENU_MAP = {
      "Admin": MENU_ADMIN,
      "PIM": MENU_PIM,
      "Leave": MENU_LEAVE,
      "Time": MENU_TIME,
      "Recruitment": MENU_RECRUITMENT,
      "My Info": MENU_MY_INFO,
      "Performance": MENU_PERFORMANCE,
      "Dashboard": MENU_DASHBOARD,
      "Claim": MENU_CLAIM,
  }

  def is_dashboard_loaded(self) -> bool:
      try:
          current_url = self.get_current_url().lower()
          result = "orangehrmlive" in current_url and "auth/login" not in current_url
          logger.info(f"Dashboard/logged in check: {result} | URL: {current_url}")
          return result
      except Exception:
          return False

  def is_logged_in(self) -> bool:
      return "dashboard" in self.get_current_url().lower()

  def logout(self) -> None:
      logger.info("Initiating logout")
      self.click(self.LOGOUT_DROPDOWN)
      self.click(self.LOGOUT_LINK)
      logger.info("logout successful.")

  def get_all_menu_items(self) -> List[WebElement]:
      return self.driver.find_elements(*self.NAV_MENU_ITEMS)

  def is_menu_item_visible(self, menu_name: str) -> bool:
      locator_map = {
          "Admin": self.MENU_ADMIN,
          "PIM": self.MENU_PIM,
          "Leave": self.MENU_LEAVE,
          "Time": self.MENU_TIME,
          "Recruitment": self.MENU_RECRUITMENT,
          "My Info": self.MENU_MY_INFO,
          "Performance": self.MENU_PERFORMANCE,
          "Dashboard": self.MENU_DASHBOARD,
          "Claim": self.MENU_CLAIM,
      }
      locator = locator_map.get(menu_name)
      if not locator:
          logger.warning(f"No locator for menu: '{menu_name}'")
          return False
      result = self.is_displayed(locator)
      logger.info(f"Menu '{menu_name}' visible: {result}")
      return result

  def click_menu_item(self, menu_name: str) -> None:
      locator = self._MENU_MAP.get(menu_name)
      if not locator:
          raise ValueError(f"Unknown menu item: '{menu_name}'")
      self.click(locator)
      logger.info(f"Clicked menu item: '{menu_name}'")

  def is_dashboard_loaded(self) -> bool:
      """
      Returns True if user is logged in anywhere in OrangeHRM.
      Checks URL instead of header element for reliability.
      """
      import time
      time.sleep(3)
      current_url = self.get_current_url().lower()
      # ✅ Accept any OrangeHRM page after login
      result = (
              "orangehrmlive" in current_url and
              "auth/login" not in current_url
      )
      logger.info(f"Dashboard loaded: {result} | URL: {current_url}")
      return result
