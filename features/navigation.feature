Feature: Navigation menu verification
  As a logged in HR system user
  The user wants all main navigation menu items to be visible and clickable
  So that the user can access different HR modules

  Background:
    Given the user is logged in as admin

  @regression @navigation
  Scenario Outline:  Verify visibility and clickable of main menu items
    Then the menu item "<menu_name>" should be visible
    And the menu item "<menu_name>" should be clickable

    Examples: Main Menu Items
       | menu_name   |
       | Admin       |
       | PIM         |
       | Leave       |
       | Time        |
       | Recruitment |
       | My Info     |
       | Performance |
       | Dashboard   |
