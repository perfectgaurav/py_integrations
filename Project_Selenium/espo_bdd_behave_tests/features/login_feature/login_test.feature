Feature: Login functionality

  Scenario: Successful login
    Given I am on the login page
    When I log in with username "username" and password "password"
    Then I should be logged in successfully

  Scenario: Unsuccessful login with invalid credentials
    Given I am on the login page
    When I log in with username "invalid_username" and password "invalid_password"
    Then I should not be logged in