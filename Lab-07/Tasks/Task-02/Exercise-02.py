from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

driver.get("https://demoqa.com/automation-practice-form")
wait.until(EC.presence_of_element_located((By.ID, "firstName")))

driver.find_element(By.ID, "firstName").send_keys("Qamar")
driver.find_element(By.ID, "lastName").send_keys("Tester")
gender = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
driver.execute_script("arguments[0].click();", gender)

phone = driver.find_element(By.ID, "userNumber")
phone.send_keys("abcdefghij")

submit = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
driver.execute_script("arguments[0].click();", submit)

value = phone.get_attribute("value")
valid = driver.execute_script("return arguments[0].checkValidity();", phone)
message = driver.execute_script("return arguments[0].validationMessage;", phone)
submitted = bool(driver.find_elements(By.ID, "example-modal-sizes-title-lg"))

print(f"Value in field: {value!r}")
print(f"Valid: {valid}, message: {message!r}, form submitted: {submitted}")

assert not submitted, "Form accepted letters in the phone number"
assert value == "" or not valid, "Letters were kept and treated as valid"
print("PASS: letters are not accepted in the phone number field")

driver.quit()