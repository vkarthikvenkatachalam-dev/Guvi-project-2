import logging

from pytest_bdd import scenarios, when, parsers, then, given

logger = logging.getLogger(__name__)
scenarios("../features/my_info.feature")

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
    dashboard_page.wait_for_url_contains("dashboard")
    assert dashboard_page.is_dashboard_loaded(), \
        "Dashboard did not load after admin login."
    logger.info("Admin login confirmed — Dashboard loaded.")

@when(parsers.parse('the user clicks on the "{menu_name}" menu item'))
def click_main_menu_item(dashboard_page, menu_name):
    dashboard_page.click_menu_item(menu_name)
    logger.info(f"Clicked main menu item: '{menu_name}'")


@then("the user should be on the My Info page")
def verify_my_info_page_loaded(my_info_page):
    assert my_info_page.is_submenu_visible("Personal Details"), \
        "TC008 FAIL: My Info page did not load — 'Personal Details' sub-menu not visible."
    logger.info("TC008 PASS: My Info page loaded successfully.")

@then(parsers.parse('the sub-menu item "{sub_menu}" should be visible'))
def verify_submenu_visible(my_info_page, sub_menu):
    assert my_info_page.is_submenu_visible(sub_menu), \
        f"TC008 FAIL: Sub-menu item '{sub_menu}' is not visible under My Info."
    logger.info(f"TC008 PASS: Sub-menu item '{sub_menu}' is visible.")

@then(parsers.parse('the sub-menu item "{sub_menu}" should open the corresponding page when clicked'))
def verify_submenu_navigates(my_info_page, sub_menu):
    my_info_page.click_submenu(sub_menu)
    current_url = my_info_page.get_current_url().lower()

    expected_url_fragments = [
        "viewpersonaldetails",
        "contactdetails",
        "emergencycontacts",
        "dependents",
        "immigration",
        "job",
        "salary",
        "reportto",
        "qualifications",
        "memberships",
        "myinfo"
    ]

    assert any(fragment in current_url for fragment in expected_url_fragments), \
        (f"TC008 FAIL: Sub-menu '{sub_menu}' did not navigate to the expected page. "
         f"Current URL: {current_url}")
    logger.info(f"TC008 PASS: Sub-menu '{sub_menu}' navigated to → {current_url}")
