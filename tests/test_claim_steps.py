import logging
from pytest_bdd import scenarios, given, parsers, when, then
from config.config_loader import Config

logger = logging.getLogger(__name__)
scenarios("../features/claim.feature")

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
def navigate_to_claim_section(dashboard_page, section):
    dashboard_page.click_menu_item(section)
    logger.info(f"Navigated to section: '{section}'")

@when(parsers.parse(
    'the user submits a claim with event "{event}" and currency "{currency}"'
))
def submit_claim_request(claim_page, event, currency):
    claim_page.submit_claim(
        event_name=event,
        currency=currency,
        remarks="Automated BDD test claim submission",
    )
    logger.info(
        f"Claim request submitted — event: '{event}', currency: '{currency}'"
    )

@then("the claim submission success message should be displayed")
def verify_claim_submission_success(claim_page):
    assert claim_page.is_success_message_displayed(), \
        "TC010 FAIL: Claim submission success message was not displayed."
    logger.info("TC010 PASS: Claim submission success message displayed.")

@when("the user views the claim history")
def view_claim_history(claim_page):
    claim_page.navigate_to_my_claims()
    logger.info("Navigated to My Claims page.")

@then("at least one claim record should be visible in the list")
def verify_claim_record_in_history(claim_page):
    count = claim_page.get_claim_row_count()
    assert count > 0, \
        "TC010 FAIL: No claim records found in My Claims history."
    logger.info(f"TC010 PASS: {count} claim record(s) found in My Claims history.")


