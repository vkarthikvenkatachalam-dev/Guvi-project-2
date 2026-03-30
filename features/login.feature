# Covers: TC001, TC002, TC003, TC007

Feature: Login Functionality
  As an HR system user
  The user wants to securely access OrangeHRM
  So the user can manage HR operations

  @smoke @login
  Scenario: Verify home URL is accessible
    Given the user opens the OrangeHRM login page
    Then the login page should load without errors

  @smoke @login
  Scenario: Validate presence of login input fields
    Given the user opens the OrangeHRM login page
    Then the username field should be visible and enabled
    And the password field should be visible and enabled

  @regression @login
  Scenario: Validate login with multiple credentials from Excel and CSV
    Given the user opens the OrangeHRM login page
    When the user attempts login with each set of credentials from the data file
    Then each login result should match the expected outcome

  @regression @login
  Scenario: Verify forgot password link functionality
    Given the user opens the OrangeHRM login page
    When the user clicks the forgot password link
    And the user enters username "Admin" to request a password reset
    Then a password reset confirmation should be displayed

