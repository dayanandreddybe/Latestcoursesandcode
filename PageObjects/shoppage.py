from selenium.webdriver.common.by import By

from utils.browserutils import Broswerutils


class ShopPage(Broswerutils):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.shop_link =(By.XPATH, "/html/body/app-root/app-navbar/div/nav/ul/li[2]/a")
        self.product_carts=(By.XPATH, "//div[@class='card h-100']")
        self.check_out=(By.XPATH, "//a[@class='nav-link btn btn-primary']")





    def add_product_to_cart(self,product_name):
        self.driver.find_element(*self.shop_link).click()
        products = self.driver.find_elements(*self.product_carts)
        for product in products:
            productname = product.find_element(By.XPATH, "div/h4/a").text
            if productname == "Black Berry":
                product.find_element(By.XPATH, "div/button").click()




    def goTocart(self):
        self.driver.find_element(*self.check_out).click()


