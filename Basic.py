import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.implicitly_wait(10)
driver.maximize_window()
driver.find_element(By.NAME,"name").send_keys("DAYANANDA REDDY")
driver.find_element(By.NAME,"email").send_keys("dayanandreddybe@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("Nirosha@12345")
driver.find_element(By.XPATH,"//input[@type='checkbox']").click()

#xpath=//input[@name="value"]
#CSS SELECTOR=input[name='value']
#CSS SELECTOR=#id,.ClassName




dd=Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
dd.select_by_visible_text("Female")
dd.select_by_index(0)
dd.select_by_index(1)
driver.find_element(By.CSS_SELECTOR,"#inlineRadio2").click()
driver.find_element(By.NAME,"bday").send_keys("17-06-1986")
driver.find_element(By.XPATH,"//input[@value='Submit']").click()
try:
    txt=driver.find_element(By.CLASS_NAME,"alert-success").text
    assert "Success" in txt
except Exception as e:
    print(e)

time.sleep(20)