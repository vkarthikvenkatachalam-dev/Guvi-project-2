
import logging
import os

from datetime import datetime
from config.config_loader import Config
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)

class Helpers:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.Browser.EXPLICIT_WAIT)

    def wait_for_element_visible(self,locator:tuple) -> WebElement:
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element
        except TimeoutException:
            logger.error(f"Timeout waiting for element to be visible: {locator}")
            raise

    def wait_for_element_clickable(self,locator:tuple) -> WebElement:
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            return element
        except TimeoutException:
            logger.error(f"Timeout waiting for element to be clickable: {locator}")
            raise

    def wait_for_text_in_element(self,locator:tuple,text:str) -> bool:
        try:
            return self.wait.until(EC.text_to_be_present_in_element(locator,text))
        except TimeoutException:
            logger.warning(f"Text {text} not found on element:{locator}")
            return False

    def take_screenshot(self,name:str="screenshot") -> str:

        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        os.makedirs("reports/screenshots",exist_ok=True)
        path = f"reports/screenshots/{name}_{timestamp}.png"
        self.driver.save_screenshot(path)
        logger.info(f"Screenshot saved to {path}")
        return path

    def is_element_present(self,locator:tuple) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False



