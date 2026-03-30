import logging

from pytest_bdd import scenarios, given, when, parsers, then

from config.config_loader import Config

logger = logging.getLogger(__name__)
scenarios("../features/user_management.feature")

@given("the user is logged in as admin")
def user_logged_in_as_admin(login_page, dashboard_page):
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

@given("the user navigates to the Admin menu")
def navigate_to_admin_menu(dashboard_page):
    dashboard_page.click_menu_item("Admin")
    logger.info("Navigated to Admin menu.")

@when(parsers.parse(
    'the user creates a new user with role "{role}" '
    'and username "{username}" and password "{password}"'
))
def create_new_user(admin_page, role, username, password):
    admin_page.create_user(
        role=role,
        employee_name="Ravi M B",   # Partial name — autocomplete selects first match
        status="Enabled",
        username=username,
        password=password,
    )
    logger.info(f"Add New User form submitted — username: '{username}', role: '{role}'")

@then("the new user should be created successfully")
def verify_new_user_created(admin_page):
    assert admin_page.is_success_toast_displayed(), \
        "TC005 FAIL: User creation success toast was not displayed."
    logger.info("TC005 PASS: New user created successfully.")

@when("the user logs out of the application")
def logout_user(dashboard_page):
    dashboard_page.logout()


@when(parsers.parse('the user logs in with username "{username}" and password "{password}"'))
def login_with_new_credentials(login_page, username, password):
    login_page.open_login_page()
    login_page.login(username, password)
    logger.info(f"Login attempted with new user credentials — username: '{username}'")

@then("the login should be successful")
def verify_new_user_login_success(dashboard_page):
    assert dashboard_page.is_logged_in(), \
        "TC005 FAIL: New user login failed — dashboard did not load."
    logger.info("TC005 PASS: New user login verified — dashboard loaded.")

@when(parsers.parse('the user searches for "{username}" in the user management list'))
def search_for_user(admin_page, username):
    admin_page.search_user(username)
    logger.info(f"Searched for username: '{username}' in User Management list.")

@then(parsers.parse('the user "{username}" should be found in the list'))
def verify_user_found_in_list(admin_page, username):
    assert admin_page.is_user_found_in_list(username), \
        f"TC006 FAIL: User '{username}' was not found in the admin user list."
    logger.info(f"TC006 PASS: User '{username}' found in admin user list.")
