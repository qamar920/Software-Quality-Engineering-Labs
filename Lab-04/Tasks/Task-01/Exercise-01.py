from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # Simple alert
    driver.find_element(By.ID, "alertButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    simple_alert = driver.switch_to.alert
    print("Simple alert:", simple_alert.text)
    simple_alert.accept()
    print("Simple alert accepted.")

    # Confirm dialog
    driver.find_element(By.ID, "confirmButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    confirm_alert = driver.switch_to.alert
    print("Confirm dialog:", confirm_alert.text)
    confirm_alert.accept()
    print("Confirm dialog accepted.")

    # Prompt dialog
    driver.find_element(By.ID, "promtButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt_alert = driver.switch_to.alert
    print("Prompt dialog:", prompt_alert.text)
    prompt_alert.send_keys("Qamar Zaman")
    prompt_alert.accept()

    prompt_result = driver.find_element(By.ID, "promptResult").text
    print("Prompt response:", prompt_result)

finally:
    driver.quit()
