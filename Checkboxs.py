import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
for checkbox in checkboxes:
    if  checkbox.get_attribute("value")==" Option2":
        driver.find_element()
        checkbox.click()
print(len(checkboxes))




time.sleep(20)