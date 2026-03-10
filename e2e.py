import time
from sys import exception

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

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
driver.find_element(By.XPATH,"//a[contains(@href,'shop')]").click()
products=driver.find_elements(By.XPATH,"//div[@class='card h-100']")
for product in products:
    productname=product.find_element(By.XPATH,"div/h4/a").text
    if productname=="Blackberry":
        product.find_element(By.XPATH,"div/button").click()
driver.find_element(By.CSS_SELECTOR,"a[class*='btn-primary']").click()
driver.find_element(By.CSS_SELECTOR,"button[class*='btn-success']").click()
driver.find_element(By.CSS_SELECTOR,"#country").send_keys("ind")
wait=WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=(NoSuchElementException,))
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT,"India"))).click()
time.sleep(2)
driver.find_element(By.XPATH,"//label[@for='checkbox2']").click()
driver.find_element(By.XPATH,"//input[@value='Purchase']").click()
txt=driver.find_element(By.CSS_SELECTOR,"div[class*='alert-success']").text
assert "Success" in txt
time.sleep(20)