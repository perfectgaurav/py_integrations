Feature: Edit Account functionality

  Scenario: Edit an account successfully
    Given I am on login page
    And I am logged in to Espo with valid credentials
    When I search for the account "Mona Mary"
    And I edit the account details with address "Sec 18, Gurugram", phone "9021342111", and email "example.com"
    Then the account should be updated successfully
