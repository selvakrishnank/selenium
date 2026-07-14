from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

username = "admin"
password = "admin" 
browser = webdriver.Chrome()
browser.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
browser.maximize_window()

time.sleep(5)



# https://username:password@domain/path