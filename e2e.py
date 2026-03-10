import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.find_element(By.XPATH,"/html/body/app-root/app-navbar/div/nav/ul/li[2]/a").click()
products=driver.find_elements(By.XPATH,"//div[@class='card h-100']")
for product in products:
    productname=product.find_element(By.XPATH,"div/h4/a").text
    if productname=="Black Berry":
        product.find_element(By.XPATH,"div/button").click()
driver.find_element(By.XPATH,"//a[@class='nav-link btn btn-primary']").click()
driver.find_element(By.XPATH,"//button[@class='btn btn-success']").click()
driver.find_element(By.ID,"country").send_keys("ind")
wait=WebDriverWait(driver,10)
wait.until(EC.presence_of_element_located((By.LINK_TEXT,'India')))
driver.find_element(By.LINK_TEXT,"India").click()
time.sleep(2)
driver.find_element(By.XPATH,"//div[@class='checkbox checkbox-primary']").click()
driver.find_element(By.XPATH,"//input[@class='btn btn-success btn-lg']").click()
success_msg=driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']").text
print(success_msg)
assert "Success! Thank you! Your order will be delivered in next few weeks :-)." in success_msg


time.sleep(20)






time.sleep(20)