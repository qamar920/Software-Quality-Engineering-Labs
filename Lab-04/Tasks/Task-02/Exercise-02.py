from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "confirmButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    confirm_alert = driver.switch_to.alert
    print("Confirm dialog:", confirm_alert.text)
    confirm_alert.dismiss()  # Click Cancel

    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)

finally:
    driver.quit()
