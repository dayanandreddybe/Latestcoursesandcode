from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/windows")

parent_window = driver.current_window_handle

driver.find_element(By.LINK_TEXT, "Click Here").click()

for window in driver.window_handles:
    if window != parent_window:   # 👈 child window only
        driver.switch_to.window(window)

        text = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.TAG_NAME, "h3"))
        ).text

        print("Text found in child window:", text)

        assert text == "New Window"

driver.switch_to.window(parent_window)
driver.quit()
