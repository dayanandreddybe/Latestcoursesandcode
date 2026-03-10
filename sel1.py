import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.find_element(By.NAME,"name").send_keys("DayanandREDDY")
driver.find_element(By.NAME,"email").send_keys("dayanandreddybe@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("Nirosha@12345")
driver.find_element(By.ID,"exampleCheck1").click()
dd=Select(driver.find_element(By.CSS_SELECTOR,"#exampleFormControlSelect1"))
dd.select_by_visible_text("Female")
#Xpath //tagname[@attribute="value"]
#CSSSELECTOR:-#id and .CLASSNAME
driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()
driver.find_element(By.XPATH,"//input[@type='date']").send_keys("17-06-1986")
driver.find_element(By.XPATH,"//input[@type='submit']").click()
txt=driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']").text
print(txt)
assert "Success!" in txt
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("hello Again")





time.sleep(20)