from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()
login_url = "https://the-internet.herokuapp.com/dropdown"
driver.get(login_url)

dropdown_element = driver.find_element(By.ID, "dropdown")
select = Select(dropdown_element)
# Select the value by visible text
# Select the value by Index
# Select the option by using a value

# select.select_by_visible_text("Option 2")
# select.select_by_index(0)
# select.select_by_value("2")


# option_count = len(select.options)

# expected_count = 3

# if option_count == expected_count:
#     print("Testcase is passed, the count is correct")
# else:
#     print("Testcase is failed, the count is failed")  

target_value = "Option 2"

for option in select.options:
    if option.text == target_value:
        option.click()
        print(f"Selected option: {target_value}")
        break
else:
    print(f"Option '{target_value}' not found in the dropdown")

time.sleep(4)
driver.quit()