Feature: User Management
  As an Admin user of OrangeHRM
  The User want to create the new system users and verify their presence
  So the user can manage system access for employees

  Background:
    Given the user is logged in as admin

  @regression @user_mgmt
  Scenario: Create new user validate login with new credentials
    Given the user navigates to the Admin menu
    When the user creates a new user with role "ESS" and username "Ravi@123459" and password "Test@1234!"
    Then the new user should be created successfully
    When the user logs out of the application
    And the user logs in with username "Ravi@123459" and password "Test@1234!"
    Then the login should be successful

  @regression @user_mgmt
  Scenario: Validate newly created user appears in admin user list
    Given the user navigates to the Admin menu
    When the user searches for "Ravi@123459" in the user management list
    Then the user "Ravi@123459" should be found in the list
