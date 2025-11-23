Feature: DemoQA Automation Suite

  @checkbox
  Scenario: Automate Checkbox Selection
    Given I navigate to "checkbox" page
    When I expand all tree levels
    And I select the main checkbox
    Then all nested checkboxes should be selected

  @dynamic
  Scenario: Validate Dynamic Properties
    Given I navigate to "dynamic properties" page
    When I wait for dynamic button to appear
    Then I verify the color change

  @forms
Scenario: Validate mandatory form field error messages
  Given I navigate to "Forms" page
  And I go to Practice Form
  When I click Submit without entering details
  Then I should see validation errors on required fields

Scenario: Validate successful form submission
  Given I navigate to "Forms" page
  And I go to Practice Form
  When I enter valid student details
  And I click Submit
  Then I should see success message

  @bookstore
  Scenario: Validate Book Store using API
    Given I navigate to "book store" page
    When I capture book names from UI
    Then I validate UI book list with API
