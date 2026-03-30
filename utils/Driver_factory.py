import os
import logging

from config.config_loader import Config
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

os.environ['WDM_LOCAL'] = '1'
os.environ['WDM_SSL_VERIFY'] = '0'

logger = logging.getLogger(__name__)


class DriverFactory:


    @staticmethod
    def get_driver():

        browser  = Config.Browser.NAME
        headless = Config.Browser.HEADLESS

        logger.info(f"Starting '{browser}' | headless={headless}")

        if browser == "edge":
            options = webdriver.EdgeOptions()
            if headless:
                options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument(f"--window-size={Config.Browser.WINDOW_SIZE}")
            options.add_argument("--disable-gpu")
            # ✅ Uses system Edge driver — no internet download needed
            driver = webdriver.Edge(options=options)

        elif browser == "firefox":
            options = webdriver.FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            w, h = Config.Browser.WINDOW_SIZE.split(",")  # ✅ fixed split
            options.add_argument(f"--width={w}")
            options.add_argument(f"--height={h}")
            driver = webdriver.Firefox(
                service=FirefoxService(GeckoDriverManager().install()),
                options=options
            )

        elif browser == "chrome":
            options = webdriver.ChromeOptions()
            if headless:
                options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument(f"--window-size={Config.Browser.WINDOW_SIZE}")
            options.add_argument("--disable-gpu")
            driver = webdriver.Chrome(
                service=ChromeService(ChromeDriverManager().install()),
                options=options,
            )

        else:
            raise ValueError(
                f"Unsupported browser '{browser}'. "
                "Set browser.name to 'chrome', 'firefox' or 'edge' in config.yaml."
            )

        driver.implicitly_wait(Config.Browser.IMPLICIT_WAIT)
        driver.maximize_window()
        logger.info("WebDriver ready.")
        return driver