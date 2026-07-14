from selenium import webdriver
from selenium.webdriver.chrome.options import Options 
import time

chrome_option = Options()
chrome_option.add_argument("--incognito")

driver = webdriver.Chrome(options = chrome_option)
driver.maximize_window()

driver.get("https://www.google.com/")
time.sleep(5)
