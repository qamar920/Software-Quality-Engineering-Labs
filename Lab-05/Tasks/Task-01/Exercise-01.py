
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 10)

    # Wait until Enable After button becomes clickable
    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    enable_button.click()
    print("Enable After button clicked.")

    # Wait until Color Change button changes to red
    color_button = (By.ID, "colorChange")
    wait.until(
        EC.text_to_be_present_in_element_attribute(
            color_button, "class", "text-danger"
        )
    )
    print("Color Change button is now red.")

    # Wait until Visible After button appears
    visible_button = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    visible_button.click()
    print("Visible After button clicked.")

finally:
    driver.quit()
