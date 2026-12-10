from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
name = "Qamar Zaman"

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "promtButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys(name)
    prompt.accept()

    result = driver.find_element(By.ID, "promptResult").text
    print("Prompt response:", result)

    if name in result:
        print("Verification successful: the name appears in the response.")
    else:
        print("Verification failed: the name was not found in the response.")

finally:
    driver.quit()
