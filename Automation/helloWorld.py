from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Firefox()
# driver = webdriver.Chrome()
# driver.get("https://www.google.com")
driver.get("https://www.python.org")

searchBar = driver.find_element(By.NAME,"q")
searchBar.send_keys("Hello World")

time.sleep(3)
driver.close()