import json
import time
from sys import exception
#pytest  -m smoke --browser_name firefox --html=reports/report.html
import pytest
from selenium import webdriver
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

from PAGEOBJECTS.checkoutandconfirmation import Checkout_Confirmation
from PAGEOBJECTS.login import LoginPage
from PAGEOBJECTS.shop import ShopPage

test_data_path="C:\\Users\\Dayananda Reddy\\Rahulshettyselenium2\\DataDriventesting\\data.json"
with open(test_data_path) as f:
    test_data=json.load(f)
    test_list=test_data["data"]
@pytest.mark.regression
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserInstance,test_list_item):
    driver=browserInstance

    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    driver.maximize_window()
    login=LoginPage(driver)
    login.login(test_list_item["userEmail"],test_list_item["userPassword"])
    login.getTitle()
    print(login.getTitle())

    shop=ShopPage(driver)
    shop.add_product_tocart(test_list_item["productName"])
    shop.gotocart()
    print(shop.getTitle())
    checkout=Checkout_Confirmation(driver)
    checkout.checkout()
    checkout.enter_delivery_address(test_list_item["countryName"])
    checkout.validate_order()
    checkout.getTitle()
    print(checkout.getTitle())


