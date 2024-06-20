Feature: Create Account functionality

  Scenario: Create an account successfully
    Given I have initialized CreateAccountTest with account data
    When I create an account
    Then the account should be created successfully
