from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time


browser = webdriver.Chrome()
browser.get("https://demo.automationtesting.in/Datepicker.html")
browser.maximize_window()

browser.find_element(By.ID, "datepicker2").click()

current_date = datetime.now()
print("current date:" ,current_date)

next_day = current_date + timedelta(days = 1)
print(next_day)
Next_day = str(next_day.day)
print(Next_day)

current_month = datetime.now().month
current_year = current_date.year

next_month =(current_month % 12) + 1
next_month_year = f"{next_month}/{current_year}"

Month_Dropdown = browser.find_element(By.CSS_SELECTOR, 'select[title="Change the month"]')
print("Displayed :", Month_Dropdown.is_displayed())
print("Enabled   :", Month_Dropdown.is_enabled())
browser.execute_script("""
arguments[0].value = arguments[1];
arguments[0].dispatchEvent(new Event('change'));
""", Month_Dropdown, next_month_year)

Year_Dropdown = browser.find_element(By.CSS_SELECTOR, 'select[title="Change the year"]')


browser.execute_script("""
arguments[0].value = "9/2023";
arguments[0].dispatchEvent(new Event("change"));
""", Year_Dropdown)

time.sleep(5)


