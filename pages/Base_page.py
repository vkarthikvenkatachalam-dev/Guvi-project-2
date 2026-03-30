import logging

from config.config_loader import Config
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement

logger = logging.getLogger(__name__)

class BasePage:

    def __init__(self,driver:WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.Browser.EXPLICIT_WAIT)

    def open(self,url:str) -> None:
        logger.info(f"Opening URL: {url}")
        self.driver.get(url)

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title

    def wait_for_url_contains(self,partial:str) -> bool:
        try:
            return self.wait.until(EC.url_contains(partial))
        except TimeoutException:
            logger.warning(f"URL did not contain '{partial}'with wait time.")
            return False

    def type_text(self,locator:tuple,text:str) ->None:
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        logger.debug(f"Typed '{text}' into element: {locator}")

    def get_text(self,locator:tuple) -> str:
        return self.find_element(locator).text.strip()


    def is_displayed(self,locator:tuple) -> bool:
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    def is_enabled(self,locator:tuple) -> bool:
        try:
            return self.find_element(locator).is_enabled()
        except(TimeoutException,NoSuchElementException):
            return False

    def is_present(self,locator:tuple) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def click(self, locator: tuple) -> None:
        from selenium.common.exceptions import StaleElementReferenceException
        for attempt in range(3):  # retry 3 times
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                logger.debug(f"Clicked element: {locator}")
                return
            except StaleElementReferenceException:
                logger.warning(f"Stale element on attempt {attempt + 1}: {locator}")
                if attempt == 2:
                    raise
            except TimeoutException:
                logger.error(f"Element not clickable: {locator}")
                raise

    def find_element(self, locator: tuple) -> WebElement:
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            logger.error(f"Element not visible within wait time: {locator}")
            raise


