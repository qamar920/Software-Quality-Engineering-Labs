import os
import unittest
from datetime import datetime
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def take_screenshot(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        name = f"failure_{self._testMethodName}_{timestamp}.png"
        self.driver.save_screenshot(name)
        print(f"Saved {os.path.abspath(name)}")

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            assert "Google" in self.driver.title
        except AssertionError:
            self.take_screenshot()
            raise

    def test_page_title_fails(self):
        try:
            self.driver.get("https://www.google.com")
            assert "Bing" in self.driver.title
        except AssertionError:
            self.take_screenshot()
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()