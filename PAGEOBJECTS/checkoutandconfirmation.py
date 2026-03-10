import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import (
    NoSuchElementException,
    ElementNotVisibleException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
    TimeoutException
)

from utils.browserutils import Browserutils


class Checkout_Confirmation(Browserutils):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.checkout_button=(By.CSS_SELECTOR, "button[class*='btn-success']")
        self.country_input=(By.CSS_SELECTOR, "#country")
        self.country_option=(By.LINK_TEXT, "India")
        self.checkbox=(By.XPATH, "//label[@for='checkbox2']")
        self.submit_button=(By.XPATH, "//input[@value='Purchase']")
        self.success_message=(By.CSS_SELECTOR, "div[class*='alert-success']")

    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()
    def enter_delivery_address(self,countryname):
        self.driver.find_element(*self.country_input).send_keys(countryname)
        wait = WebDriverWait(self.driver, 10, poll_frequency=2, ignored_exceptions=(NoSuchElementException,))
        wait.until(expected_conditions.presence_of_element_located((self.country_option))).click()
        time.sleep(2)
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submit_button).click()

    def validate_order(self):
        txt = self.driver.find_element(*self.success_message).text
        assert "Success" in txt
        time.sleep(20)


