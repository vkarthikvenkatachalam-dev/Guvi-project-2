Feature: Leave Application
  As an Admin user of OrangeHRM
  The user wants to assign leave to an employee
  So that the leave is recorded in the system

  Background:
    Given the user is logged in as admin

  @regression @leave
  Scenario: Assign leave to an employee and verify success message
  Given the user navigates to the "Leave" section
  When  the user assigns leave to employee "Russel  Hamilton" with leave type "CAN - FMLA" from "2026-03-26" to "2026-03-26"
  Then  the leave assignment success message should be displayed

