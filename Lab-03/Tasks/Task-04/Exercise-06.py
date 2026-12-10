from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

URL = "https://demoqa.com/select-menu"



driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    driver.get(URL)
    element = wait.until(EC.presence_of_element_located((By.ID, "oldSelectMenu")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    dropdown = Select(element)

    options = dropdown.options
    print("Options:", [(o.get_attribute("value"), o.text) for o in options])

    text_target = options[2].text
    dropdown.select_by_visible_text(text_target)
    print(f"select_by_visible_text({text_target!r}) -> {dropdown.first_selected_option.text!r}")
    assert dropdown.first_selected_option.text == text_target

    dropdown.select_by_index(4)
    print(f"select_by_index(4) -> {dropdown.first_selected_option.text!r}")
    assert dropdown.first_selected_option == options[4]

    value_target = options[6].get_attribute("value")
    dropdown.select_by_value(value_target)
    print(f"select_by_value({value_target!r}) -> {dropdown.first_selected_option.text!r}")
    assert dropdown.first_selected_option.get_attribute("value") == value_target
finally:
    driver.quit()


