from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://the-internet.herokuapp.com/nested_frames")
browser.maximize_window()

# Switching to Top Frame
browser.switch_to.frame("frame-top")

# Switching to Middle Frame
browser.switch_to.frame("frame-middle")

content = browser.find_element(By.ID, "content").text
print("Content in Middle Frame", content)

# Switching to Default content
browser.switch_to.default_content()

# Switching to Bottom Frame
browser.switch_to.frame("frame-bottom")
content_bottom = browser.find_element(By.TAG_NAME, "body").text
print("Content in Bottom Frame", content_bottom)

time.sleep(7)
