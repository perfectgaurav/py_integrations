Feature: Account editing functionality

  Background:
    Given I am on the login page
    And I am logged in to Espo with valid credentials

  Scenario Outline: Successful account editing
    When I search for the account "<account_name>"
    When I edit the account details with address "<address>", phone "<phone>", and email "<email>"
    Then the account should be updated successfully

    Examples:
      | account_name | address          | phone       | email         |
      | Mona Mary    | Sec 18, Gurugram | 9021342111  | example.com   |
