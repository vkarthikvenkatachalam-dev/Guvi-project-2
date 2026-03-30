Feature: Claim Request Submission
  As an employee of OrangeHRM
  The user wants to initiate and submit claim request
  So that the request is recorded and visible on claim history

  Background:
    Given the user is logged in as admin

  @regression @claim
  Scenario: Initiate and submit a new claim request
    Given the user navigates to the "Claim" section
    When the user submits a claim with event "Travel Allowance" and currency "Euro"
    Then the claim submission success message should be displayed

  @regression @claim
  Scenario: Verify submitted claim appears in claim history
    Given the user navigates to the "Claim" section
    When the user views the claim history
    Then at least one claim record should be visible in the list