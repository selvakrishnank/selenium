from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("http://selenium.dev/")
driver.switch_to.new_window()
driver.get("https://www.google.com/")
number_of_tabs = len(driver.window_handles)
print(number_of_tabs)
tab_value = driver.window_handles
print(tab_value)
current_tab = driver.current_window_handle
print(current_tab)
driver.find_element(By.CSS_SELECTOR,'div[class="FPdoLc T14B5e iThwld"] input[name="btnI"]').click()
First_tab = driver.window_handles[0]

if current_tab != First_tab:
    driver.switch_to.window(First_tab)
driver.find_element(By.XPATH, "//span[normalize-space()='Downloads']").click()    
time.sleep(5)