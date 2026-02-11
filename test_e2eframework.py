import json
import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.CheckoutandConfirmation import CheckoutAndConfirmation
from PageObjects.login import LoginPage
from PageObjects.shoppage import ShopPage
test_data_path="C:\\Users\\Dayananda Reddy\\PycharmProjects\\rahulshettyselenium\\Data_Driven_testing\\test_e2eframework.json"
with open(test_data_path) as f:
    test_data=json.load(f)
    test_list=test_data["data"]
@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserInstance,test_list_item):
    driver = browserInstance
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    loginpage=LoginPage(driver)
    print(loginpage.getTitle())
    loginpage.Login(test_list_item["userEmail"],test_list_item["userPassword"])
    shoppage = ShopPage(driver)
    print(shoppage.getTitle())
    shoppage.add_product_to_cart(test_list_item["productName"])
    shoppage.goTocart()
    checkout=CheckoutAndConfirmation(driver)
    checkout.Checkout()
    checkout.enter_delivery_address("India")
    checkout.validateorder()




