import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
expected_list=['Cucumber - 1 Kg', 'Raspberry - 1/4 Kg', 'Strawberry - 1/4 Kg']
actual_list=[]
driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()

driver.implicitly_wait(2)
driver.find_element(By.XPATH,"//input[@type='search']").send_keys("ber")
time.sleep(5)
results=driver.find_elements(By.XPATH,"//div[@class='products']/div")
print(len(results))
count=len(results)
assert count>0

for result in results:
    actual_list.append(result.find_element(By.XPATH,"h4").text)
    result.find_element(By.XPATH,"div/button").click()
assert actual_list==expected_list
print(actual_list)
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[normalize-space()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
wait=WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))

info=driver.find_element(By.CSS_SELECTOR,".promoInfo").text
print(info)
#driver.find_element(By.XPATH,"//button[normalize-space()='Place Order']").click()

prices=driver.find_elements(By.XPATH,"//table[@class='cartTable']//tbody/tr/td[5]")
sum=0
for price in prices:
    sum=sum+int(price.text)
print(sum)
totalamount=int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)

assert sum == totalamount
discamount=int(float(driver.find_element(By.XPATH,"//span[@class='discountAmt']").text))
assert totalamount > discamount


time.sleep(10)