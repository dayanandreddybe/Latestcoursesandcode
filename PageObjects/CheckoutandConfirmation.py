import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.browserutils import Broswerutils


class CheckoutAndConfirmation(Broswerutils):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.check=(By.XPATH, "//button[@class='btn btn-success']")
        self.entercountry=(By.ID, "country")
        self.country_option=(By.LINK_TEXT, 'India')
        self.checkbox=(By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.submitbutton=(By.XPATH, "//input[@class='btn btn-success btn-lg']")
        self.textmessage=(By.XPATH, "//div[@class='alert alert-success alert-dismissible']")

    def Checkout(self):
        self.driver.find_element(*self.check).click()

    def enter_delivery_address(self,countryName):
        self.driver.find_element(*self.entercountry).send_keys(countryName)
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located((self.country_option)))
        self.driver.find_element(*self.country_option).click()
        time.sleep(2)
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submitbutton).click()


    def validateorder(self):
        success_msg = self.driver.find_element(*self.textmessage).text
        print(success_msg)
        assert "Success! Thank you! Your order will be delivered in next few weeks :-)." in success_msg





