import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options 

class loginTest(unittest.TestCase):
    def setUp(self):
        options = Options()
        options.binary_location = "/usr/bin/brave-browser"
        self.driver = webdriver.Chrome(options=options)
        self.driver.get("https://the-internet.herokuapp.com/login")
        
    def testValidLogin(self):
        """
        Feature: Login
          Scenario: Valid login
            Given I am on the login page
            When I enter username "tomsmith" and password "SuperSecretPassword!"
            And I click the login button
            Then I should see a success message
        """
        driver = self.driver
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        successMessage = WebDriverWait(driver, 10).until( EC.presence_of_element_located((By.ID, "flash")) ).text
        self.assertIn("You logged into a secure area!", successMessage)

    def testInvalidLogin(self):
        """
        Feature: Login
          Scenario: Invalid login
            Given I am on the login page
            When I enter username "GeorgeDroid" and password "ICantBreathe"
            And I click the login button
            Then I should see an error message
            """
        driver = self.driver
        driver.find_element(By.ID, "username").send_keys("GeorgeDroid")
        driver.find_element(By.ID, "password").send_keys("ICantBreathe")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        errorMessage = WebDriverWait(driver, 10).until( EC.presence_of_element_located((By.ID, "flash")) ).text
        self.assertIn("Your username is invalid!", errorMessage)

    def killMyself(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()