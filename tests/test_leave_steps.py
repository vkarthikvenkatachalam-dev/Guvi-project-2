import logging

import pytest
from pytest_bdd import scenarios, given, parsers, when, then

from config.config_loader import Config

logger = logging.getLogger(__name__)
scenarios("../features/leave.feature")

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

@given(parsers.parse('the user navigates to the "{section}" section'))
def navigate_to_section(dashboard_page, section):
    dashboard_page.click_menu_item(section)
    logger.info(f"Navigated to section: '{section}'")


@when(parsers.parse(
    'the user assigns leave to employee "{employee}" '
    'with leave type "{leave_type}" '
    'from "{from_date}" to "{to_date}"'
))
def user_assigns_leave(leave_page, employee, leave_type, from_date, to_date):
    leave_page.assign_leave(
        employee_name=employee,
        leave_type=leave_type,
        from_date=from_date,
        to_date=to_date,
        comment="Automated BDD test leave assignment",
    )
    logger.info(f"Leave assigned to: '{employee}'")

@then("the leave assignment success message should be displayed")
def verify_leave_success(leave_page):
    assert leave_page.is_success_message_displayed(), \
        "TC009 FAIL: Leave assignment success message not displayed."
    logger.info("TC009 PASS: Leave assignment success.")

