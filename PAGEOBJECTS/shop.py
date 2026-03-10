import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserutils import Browserutils


class ShopPage(Browserutils):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        #self.shop_link=(By.XPATH, "//a[contains(@href,'shop')]")
        self.product_cards=(By.XPATH, "//div[@class='card h-100']")
        self.clickcart=(By.CSS_SELECTOR,"a[class*='btn-primary']")


    def add_product_tocart(self,product_name):
        #self.driver.find_element(*self.shop_link).click()
        products = self.driver.find_elements(*self.product_cards)
        for product in products:
            productname = product.find_element(By.XPATH, "div/h4/a").text
            if productname == product_name:
                product.find_element(By.XPATH, "div/button").click()
    def gotocart(self):
        #wait=WebDriverWait(self.driver,10,poll_frequency=2,ignored_exceptions=[NoSuchElementException])
        #wait.until(expected_conditions.presence_of_element_located(*self.clickcart)).click()
        time.sleep(10)
        self.driver.find_element(*self.clickcart).click()