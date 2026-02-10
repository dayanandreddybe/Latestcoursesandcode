import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/client/#/auth/login")
driver.find_element(By.LINK_TEXT,"Forgot password?").click()
driver.find_element(By.XPATH,"//input[@formcontrolname='userEmail']").send_keys("dayanandreddybe@gmail.com")
driver.find_element(By.CSS_SELECTOR,"#userPassword").send_keys("Nirosha@12345")
driver.find_element(By.CSS_SELECTOR,"#confirmPassword").send_keys("Nirosha@12345")
driver.find_element(By.XPATH,"//button[text()='Save New Password']").click()
time.sleep(20)