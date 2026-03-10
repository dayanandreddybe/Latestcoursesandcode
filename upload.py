from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

file_path = r"C:\Users\Dayananda Reddy\Downloads\download.xlsx"

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")
driver.maximize_window()
driver.implicitly_wait(5)

# Download the file
driver.find_element(By.ID, "downloadButton").click()

# Upload the edited Excel file
file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
file_input.send_keys(file_path)

# Toast message validation
toast_locator = (By.XPATH, "//div[@role='alert']/div[2]")
wait = WebDriverWait(driver, 10)
toast = wait.until(EC.visibility_of_element_located(toast_locator))

print(toast.text)

driver.quit()
