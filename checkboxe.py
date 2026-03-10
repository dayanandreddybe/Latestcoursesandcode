import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
elements=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
print(len(elements))
for ele in elements:
    if ele.get_attribute("value")=="option2":
        ele.click()


time.sleep(10)