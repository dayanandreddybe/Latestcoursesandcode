#click on column header
#collect items to veggie list=>veggie list
#sort this veggies list=>new sorted list
#Browserzsorted list=newsortedList
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

def test_sort(browserInstance):
    driver=browserInstance
    browsersortedveggies=[]
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.find_element(By.XPATH,"/html/body/div/div/div[1]/div/div/div/div/table/thead/tr/th[1]").click()
    vegggiewebelements=driver.find_elements(By.XPATH,"//tr/td[1]")
    for ele in vegggiewebelements:
        browsersortedveggies.append(ele.text)
        originalbrowsersortedveggies=browsersortedveggies.copy()
        browsersortedveggies.sort()
        print(browsersortedveggies)
        assert browsersortedveggies == originalbrowsersortedveggies









time.sleep(20)