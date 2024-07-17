Feature: Edit Account functionality

  Scenario: Create and edit an account successfully
    Given I have initialized EditAccountTest with account data
    When I create an account for editing
    And I edit the account with updated name "Kaushik"
    Then the account should be updated successfully with name "Kaushik"
