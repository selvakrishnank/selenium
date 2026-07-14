from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://the-internet.herokuapp.com/iframe")
browser.maximize_window()
iframe = browser.find_element(By.ID, "mce_0_ifr")
browser.switch_to.frame(iframe)
Text_Editor = browser.find_element(By.ID, "tinymce")
Text_Editor.clear()
Text_Editor.send_keys("Hellow World")
time.sleep(10)
browser.switch_to.default_content()
selenium_link = browser.find_element(By.XPATH, '//a[normalize-space()="Elemental Selenium"]')
selenium_link.click()
time.sleep(5)