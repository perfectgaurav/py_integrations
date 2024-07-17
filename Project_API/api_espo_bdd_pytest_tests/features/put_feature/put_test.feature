Feature: Edit Account functionality

  Scenario Outline: Create and edit an account successfully
    Given I have initialized EditAccountTest with account data
    When I create an account for editing
    And I edit the account with updated name "<account_name>"
    Then the account should be updated successfully with name "<account_name>"

    Examples:
      | account_name |
      | Kaushik   |

