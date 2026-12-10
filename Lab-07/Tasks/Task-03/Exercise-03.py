from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

driver.get("https://demoqa.com/login")
wait.until(EC.presence_of_element_located((By.ID, "userName")))

driver.find_element(By.ID, "userName").send_keys("qamar_tester")
driver.find_element(By.ID, "password").send_keys("WrongPassword@123")

login = driver.find_element(By.ID, "login")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", login)
driver.execute_script("arguments[0].click();", login)

error = wait.until(EC.visibility_of_element_located((By.ID, "name")))
print(f"Error shown: {error.text!r}")
assert "invalid" in error.text.lower()
print("PASS: wrong password shows an error")

driver.quit()