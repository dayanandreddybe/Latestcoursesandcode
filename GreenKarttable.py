import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"//input[@type='search']").send_keys("ber")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(5)
products=driver.find_elements(By.XPATH,"//div[@class='products']/div")
for product in products:
    product.find_element(By.XPATH,'div/button').click()
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[normalize-space()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
txt=driver.find_element(By.CSS_SELECTOR,".promoInfo").text
print(txt)
prices=driver.find_elements(By.XPATH,"//tr/td[5]/p")
sum=0
for price in prices:
    sum=sum+int(price.text)
print(sum)


totaltxt=int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)
print(totaltxt)
assert sum==int(totaltxt)
discamount=int(float(driver.find_element(By.CSS_SELECTOR,".discountAmt").text))
print(float(discamount))
assert totaltxt>discamount





time.sleep(20)




















time.sleep(15)