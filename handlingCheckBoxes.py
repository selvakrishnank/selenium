from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

browser = webdriver.Chrome()
browser.get("https://www.qa-practice.com/elements/checkbox/mult_checkbox")
browser.maximize_window()
browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
browser.find_element(By.XPATH, "//input[@id='id_checkboxes_0']").click()
time.sleep(3)
browser.find_element(By.XPATH, "//input[@id='id_checkboxes_0']").click()
checkboxes = browser.find_elements(By.XPATH,"//input[@type='checkbox']")
for checkbox in checkboxes:
    checkbox.send_keys(Keys.SPACE)

check_count = 0

for checkbox in checkboxes:
    if checkbox.is_selected():
        check_count += 1

expected_check_count = 3

if check_count == expected_check_count:
    print("All checkboxes are checked.")
else:
    print(f"Only {check_count} checkboxes are checked, expected {expected_check_count}.")    
time.sleep(3)
browser.close()