import logging
import os

import pytest
from datetime import datetime
from config.config_loader import Config
from pytest_bdd import given, when

from pages.Admin_page import AdminPage
from pages.Dashboard_page import DashboardPage
from pages.Leavepage import LeavePage
from pages.My_info import MyInfoPage
from pages.claim_page import ClaimPage
from pages.login_page import LoginPage
from utils.Driver_factory import DriverFactory, logger
from utils.data_reader import DataReader

logger = logging.getLogger(__name__)

@pytest.fixture(scope="function")
def driver():
    web_driver = DriverFactory.get_driver()
    logger.info("webdriver started")
    yield web_driver
    web_driver.quit()
    logger.info("webdriver closed")


@pytest.fixture(scope="session")
def login_test_data():
    data = DataReader.get_login_data()
    logger.info(f"login_test_data: {len(data)} rows loaded.")
    return data


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture()
def dashboard_page(driver):
    return DashboardPage(driver)

@pytest.fixture()
def admin_page(driver):
    return AdminPage(driver)

@pytest.fixture()
def my_info_page(driver):
    return MyInfoPage(driver)

@pytest.fixture()
def leave_page(driver):
    return LeavePage(driver)

@pytest.fixture()
def claim_page(driver):
    return ClaimPage(driver)

@given("the user opens the OrangeHRM login page")
def user_opens_login_page(login_page):
    login_page.open_login_page()

@given ("the user is logged in as admin ")
def user_logged_in_as_admin(login_page, dashboard_page):
    login_page.open_login_page()
    login_page.login(Config.Credentials.ADMIN_USERNAME,Config.Credentials.ADMIN_PASSWORD)
    assert dashboard_page.is_dashboard_loaded(),\
        "Dashboard not loaded after admin login."
    logger.info("Admin logged in-Dashboard loaded")

@when ("the user logs out of application")
def user_logs_out(dashboard_page):
    dashboard_page.logout()
    logger.info("user logged out")

@pytest.hookimpl(hookwrapper=True)

def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            try:
                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                path = os.path.join(Config.Reporting.SCREENSHOT_DIR,f"FAIL_{item.name}_{ts}.png")
                os.makedirs(Config.Reporting.SCREENSHOT_DIR,exist_ok=True)
                drv.save_screenshot(path)
                logger.warning(f"Failure screenshot -> {path}")
            except Exception as exc:
                logger.error(f"could not save screenshot : {exc}")









