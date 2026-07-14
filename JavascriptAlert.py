from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://the-internet.herokuapp.com/javascript_alerts")
browser.maximize_window()

AlertButton = browser.find_element(By.XPATH, '//button[normalize-space()="Click for JS Prompt"]')
AlertButton.click()
alert = browser.switch_to.alert
alert_text = alert.text
print(alert_text)
time.sleep(5)
alert.send_keys("Hellow World")
alert.accept()
time.sleep(5)

