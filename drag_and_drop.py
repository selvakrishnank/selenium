from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

browser = webdriver.Chrome()
browser.get("https://the-internet.herokuapp.com/drag_and_drop")
browser.maximize_window()

source_element = browser.find_element(By.ID, "column-a")
destination_element = browser.find_element(By.ID, "column-b")

actions = ActionChains(browser)
actions.drag_and_drop(source_element,destination_element).perform()

time.sleep(5)
browser.quit()