from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/automation-practice-form"


def js_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    driver.execute_script("arguments[0].click();", element)



driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)


driver.get(URL)
wait.until(EC.presence_of_element_located((By.ID, "hobbies-checkbox-1")))

checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")

initial = checkbox.is_selected()
print(f"Initial state: selected={initial}")

js_click(driver, label)
after_first = checkbox.is_selected()
print(f"After first click: selected={after_first}")
assert after_first != initial, "State did not change after the first click."

js_click(driver, label)
after_second = checkbox.is_selected()
print(f"After second click: selected={after_second}")
assert after_second == initial, "State did not return to the initial value."

print("Checkbox toggled and restored correctly.")

driver.quit()
