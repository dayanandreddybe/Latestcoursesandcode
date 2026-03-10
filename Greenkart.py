import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import wait
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"//*[@id='root']/div/header/div/div[2]/form/input").send_keys("ber")

driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(5)
results=driver.find_elements(By.XPATH,"//div[@class='products']/div")
print(len(results))
for result in results:
    result.find_element(By.XPATH,"div/button").click()
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[normalize-space()='PROCEED TO CHECKOUT']").click()
#time.sleep(10)
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
time.sleep(10)
txt=driver.find_element(By.CSS_SELECTOR,".promoInfo").text
print(txt)
time.sleep(2)
wait=WebDriverWait(driver,10)
wait.until(

    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Place Order')]"))

).click()
print("Clicked Place Order")
print("Current URL:", driver.current_url)


dropdown = Select(wait.until(EC.presence_of_element_located((By.XPATH, "//select"))))
dropdown.select_by_visible_text("India")
driver.find_element(By.CSS_SELECTOR,".chkAgree") .click()
driver.find_element(By.XPATH,"//button[text()='Proceed']").click()
success_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".wrapperTwo"))).text
print("Success Message:", success_text)
assert "Thank you" in success_text
print("✅ TEST PASSED - Order placed successfully")



time.sleep(5)