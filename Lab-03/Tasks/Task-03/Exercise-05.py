from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/automation-practice-form"


def js_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    driver.execute_script("arguments[0].click();", element)


def selected_options(radios):
    """Return the values of every radio in the group that is currently selected."""
    return [r.get_attribute("value") for r in radios if r.is_selected()]



driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    driver.get(URL)
    wait.until(EC.presence_of_element_located((By.ID, "gender-radio-1")))

    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    print("Available options:", [r.get_attribute("value") for r in radios])
    print("Selected before any click:", selected_options(radios))

    first = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    js_click(driver, first)
    print("After selecting option 1:", selected_options(radios))
    assert radios[0].is_selected(), "Option 1 should be selected."

    second = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']")
    js_click(driver, second)
    print("After selecting option 2:", selected_options(radios))
    assert radios[1].is_selected(), "Option 2 should be selected."
    assert not radios[0].is_selected(), "Option 1 should no longer be selected."
    assert len(selected_options(radios)) == 1, "More than one radio is selected."

    print("Only one option in the group stays selected.")
finally:
    driver.quit()

