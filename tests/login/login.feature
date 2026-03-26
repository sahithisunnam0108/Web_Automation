
Feature: Flipkart Login
  As a user
  I want to enter my phone number on the login page
  So that I can request an OTP to login

  Background:
    Given The user has opened the Flipkart login page

  @test
  Scenario: Invalid OTP scenario
    When The user enters a valid phone number "9392607650"
    And The user clicks on "Request OTP" button
    And The user enters a random OTP "123456"
    Then An invalid OTP error should be displayed

  Scenario: User enters an invalid phone number
    When The user enters an invalid phone number "12345"
    And The user clicks on "Request OTP" button
    Then An error message should be displayed