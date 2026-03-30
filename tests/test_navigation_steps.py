import logging

from pytest_bdd import scenarios, then, parsers, given

logger = logging.getLogger(__name__)

scenarios("../features/navigation.feature")

@given("the user is logged in as admin")
def user_logged_in_as_admin(login_page, dashboard_page):
    from config.config_loader import Config
    login_page.open_login_page()
    login_page.login(
        Config.Credentials.ADMIN_USERNAME,
        Config.Credentials.ADMIN_PASSWORD
    )
    import time
    time.sleep(5)
    assert dashboard_page.is_dashboard_loaded(), \
        "Dashboard did not load after admin login."
    logger.info("Admin login confirmed — Dashboard loaded.")


@then(parsers.parse('the menu item "{menu_name}" should be visible'))
def verify_menu_item_visible(dashboard_page, menu_name):
    assert dashboard_page.is_menu_item_visible(menu_name), \
        f"TC004 FAIL: Menu item '{menu_name}' is not visible on the dashboard."
    logger.info(f"TC004 PASS: Menu item '{menu_name}' is visible.")

@then(parsers.parse('the menu item "{menu_name}" should be clickable'))
def verify_menu_item_clickable(dashboard_page, menu_name):
    try:
        dashboard_page.click_menu_item(menu_name)
        logger.info(f"TC004 PASS: Menu item '{menu_name}' is clickable.")
        # Navigate back to Dashboard to reset state for next outline row
        dashboard_page.click_menu_item("Dashboard")
    except Exception as exc:
        raise AssertionError(
            f"TC004 FAIL: Menu item '{menu_name}' could not be clicked. "
            f"Reason: {exc}"
        )
