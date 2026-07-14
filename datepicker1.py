from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://www.globalsqa.com/demo-site/datepicker/")
browser.maximize_window()

browser.find_element(By.XPATH, "//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//a[@class='close_img']").click()
frame = browser.find_element(By.XPATH, "//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//iframe[@class='demo-frame']")
browser.switch_to.frame(frame)
time.sleep(5)

browser.find_element(By.CSS_SELECTOR, "#datepicker").click()
current_date = datetime.now() 
next_date = current_date + timedelta(days=0)
formatted_date = next_date.strftime("%m/%d/%y")

browser.find_element(By.CSS_SELECTOR, "#datepicker").send_keys(formatted_date + Keys.TAB)

time.sleep(5)

browser.quit()