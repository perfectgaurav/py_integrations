Feature: Delete Account functionality

  Scenario: Create and delete an account successfully
    Given I have initialized DeleteAccountTest with account data
    When I create an account for deletion
    And I delete the account
    Then the account should be deleted successfully
