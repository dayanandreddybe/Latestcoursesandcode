import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver =webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
driver.find_element(By.ID,"autosuggest").send_keys("ind")

time.sleep(2)
countries=driver.find_elements(By.XPATH,"//li[@class='ui-menu-item']/a")
print(len(countries))
for country in countries:
    if country.text == "India":
        country.click()
        break

txt=driver.find_element(By.ID,"autosuggest").get_attribute("value")
print(txt)

assert driver.find_element(By.ID,"autosuggest").get_attribute("value")==txt
time.sleep(20)