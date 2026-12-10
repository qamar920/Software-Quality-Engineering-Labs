
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import perf_counter

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    # Implicit Wait
    driver.implicitly_wait(10)

    start_time = perf_counter()

    implicit_element = driver.find_element(
        By.ID, "enableAfter"
    )

    implicit_time = perf_counter() - start_time

    print("Implicit Wait:")
    print("Element found:", implicit_element.get_attribute("id"))
    print("Time taken: {:.2f} seconds".format(implicit_time))

    # Disable implicit wait
    driver.implicitly_wait(0)

    # Explicit Wait
    start_time = perf_counter()

    explicit_element = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    explicit_time = perf_counter() - start_time

    print("\nExplicit Wait:")
    print("Element found:", explicit_element.get_attribute("id"))
    print("Time taken: {:.2f} seconds".format(explicit_time))

    # Comparison
    print("\nWait Time Comparison:")
    print("Implicit Wait: {:.2f} seconds".format(implicit_time))
    print("Explicit Wait: {:.2f} seconds".format(explicit_time))

finally:
    driver.quit()
