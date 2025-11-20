import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
import time


class TestFooter:
    @classmethod
    def setup_class(cls):
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        cls.driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )
        cls.driver.implicitly_wait(10)

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
    
    def test_footer_exists_on_homepage(self):
        self.driver.get("https://only.digital/")
        time.sleep(2)
        footer = self.driver.find_element(By.TAG_NAME, "footer")
        assert footer is not None
        assert footer.is_displayed()

    
    def test_footer_contains_links(self):
        self.driver.get("https://only.digital/")
        time.sleep(2)
        footer = self.driver.find_element(By.TAG_NAME, "footer")
        links = footer.find_elements(By.TAG_NAME, "a")
        assert len(links) > 0

    
    def test_footer_contains_nav_links(self):
        self.driver.get("https://only.digital/")
        time.sleep(2)
        footer = self.driver.find_element(By.TAG_NAME, "footer")
        nav_links = footer.find_elements(By.XPATH, ".//a[@href]")
        assert len(nav_links) > 0
    

    def test_footer_responsive(self):
        self.driver.get("https://only.digital/")
        self.driver.set_window_size(375, 667)
        time.sleep(2)
        footer = self.driver.find_element(By.TAG_NAME, "footer")
        assert footer.is_displayed()

  
       

