from selenium import webdriver

sites = {
    "google": "https://www.google.com",
    "wikipedia": "https://www.wikipedia.org",
    "github": "https://github.com",
}

driver = webdriver.Chrome()
driver.maximize_window()

for name, url in sites.items():
    driver.get(url)
    driver.implicitly_wait(5)
    driver.save_screenshot(f"{name}.png")
    print(f"Saved {name}.png")

driver.quit()