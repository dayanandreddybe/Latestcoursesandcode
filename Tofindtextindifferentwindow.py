from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/#")
driver.maximize_window()
driver.find_element(By.ID,"PopUp").click()
windows=driver.window_handles
for window in windows:
    print(driver.title)
parent=driver.current_window_handle
target_text = "Selenium"
found = False

for window in driver.window_handles:
    driver.switch_to.window(window)
    elements = driver.find_elements(By.XPATH, f"//*[contains(text(),'{target_text}')]")
    if elements:
        print("✅ Found in window:", driver.title)
        found = True
        break
if not found:
    print("❌ Text not found in any window")
    driver.switch_to.window(parent)

