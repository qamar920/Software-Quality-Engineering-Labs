from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

driver.get("https://demoqa.com/automation-practice-form")
wait.until(EC.presence_of_element_located((By.ID, "firstName")))

submit = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
driver.execute_script("arguments[0].click();", submit)

required = {
    "First name": "firstName",
    "Last name": "lastName",
    "Mobile": "userNumber",
    "Gender": "gender-radio-1",
}

for label, field_id in required.items():
    field = driver.find_element(By.ID, field_id)
    valid = driver.execute_script("return arguments[0].checkValidity();", field)
    message = driver.execute_script("return arguments[0].validationMessage;", field)
    print(f"{label}: valid={valid}, message={message!r}")
    assert not valid, f"{label} should be invalid when empty"
    assert message != "", f"{label} should show an error message"

form_class = driver.find_element(By.ID, "userForm").get_attribute("class")
assert "was-validated" in form_class, "Form was not marked as validated"

assert not driver.find_elements(By.ID, "example-modal-sizes-title-lg"), "Form was submitted"
print("PASS: empty form was blocked and every required field shows an error")

driver.quit()