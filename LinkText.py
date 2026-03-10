from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/client/#/auth/login")
driver.find_element(By.LINK_TEXT,"Forgot password?").click()
driver.find_element(By.XPATH,"/html/body/app-root/app-password-new/div/div/div/div/div[2]/form/div[1]/input").send_keys("dayanandreddybe@gmail.com")
driver.find_element(By.XPATH,"html/body/app-root/app-password-new/div/div/div/div/div[2]/form/div[2]/input").send_keys("Nirosha@12345")
driver.find_element(By.XPATH,"html/body/app-root/app-password-new/div/div/div/div/div[2]/form/div[3]/input").send_keys("Nirosha@12345")
driver.find_element(By.XPATH,"//button[normalize-space()='Save New Password']").click()