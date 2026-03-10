import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
expected_result=['Cucumber - 1 Kg','Raspberry - 1/4 Kg','Strawberry - 1/4 Kg']
driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"//input[@type='search']").send_keys("ber")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(5)
actualresult=[]
veggies=driver.find_elements(By.XPATH,"//div[@class='product' ]//h4")
for veg in veggies:
    actualresult.append(veg.text)
print(actualresult)
assert expected_result==actualresult