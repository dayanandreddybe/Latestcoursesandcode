import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
@pytest.mark.sanity
def test_sorting(browserInstance):
    browsersortedveg = []
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.maximize_window()

    # click on column
    driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
    # collect all veggie names=>veggielist
    veggies = driver.find_elements(By.XPATH, "//tr/td[1]")
    for veg in veggies:
        browsersortedveg.append(veg.text)
    print(browsersortedveg)
    orginalsortedveg = browsersortedveg.copy()
    # sort this veggie list=>newsortedlist
    browsersortedveg.sort()
    # veggielist==newsortedlist
    assert browsersortedveg == orginalsortedveg


