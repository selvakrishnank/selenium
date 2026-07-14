from selenium import webdriver
from selenium.webdriver.common.by import By
import time

viewport = [(1024, 768), (768, 1024), (375, 667), (414, 896), (360, 640)]
driver = webdriver.Chrome()
driver.get("https://www.google.com/")
try:
    for width,height in viewport:
        driver.set_window_size(width, height)
        time.sleep(3)

finally:
    driver.close()        

time.sleep(3)