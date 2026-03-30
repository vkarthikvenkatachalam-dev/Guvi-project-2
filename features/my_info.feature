# features/my_info.feature
# Covers: TC008

Feature: My Info Section Validation
  As a logged-in HR system user
  The user wants all sub-menu items under My Info to be present and navigable
  So that the user can access personal HR information

  Background:
    Given the user is logged in as admin

  @smoke @my_info
  Scenario: Navigate to My Info section
    When the user clicks on the "My Info" menu item
    Then the user should be on the My Info page

  @regression @my_info
  Scenario Outline: Validate presence and clickability of My Info sub-menu items
    When  the user clicks on the "My Info" menu item
    Then  the sub-menu item "<sub_menu>" should be visible
    And   the sub-menu item "<sub_menu>" should open the corresponding page when clicked

    Examples: My Info Sub-Menus
      | sub_menu           |
      | Personal Details   |
      | Contact Details    |
      | Emergency Contacts |
      | Dependents         |
      | Immigration        |
      | Job                |
      | Salary             |
      | Report-to          |
      | Qualifications     |
      | Memberships        |



