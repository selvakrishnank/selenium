from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://demoqa.com/webtables")
browser.maximize_window()
table = browser.find_element(By.CSS_SELECTOR, ".-striped.-highlight.table.table-striped.table-bordered.table-hover")
rows = table.find_elements(By.TAG_NAME, "tr")
row_count = len(rows)
print(row_count)
target_value = "Alden"
found = False
for row in rows:
    cells = row.find_elements(By.TAG_NAME, "td")
    for cell in cells:
        if target_value in cell.text:
            print(f"Value Found: {target_value}")
            found = True
            break
    if found:
        break
    if not found:
        print(f"Target valiue {target_value} not found")
time.sleep(5)