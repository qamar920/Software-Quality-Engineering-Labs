from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.python.org")

header = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.TAG_NAME, "header"))
)

header.screenshot("header.png")
print("Saved header.png")

driver.quit()