from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


class SearchPage:

    def __init__(self, driver):
        self.driver = driver

        self.search_icon = (
            By.XPATH,
            "//summary[contains(@aria-label,'Search')]"
        )

        self.search_box = (
            By.XPATH,
            "//input[@id='Search-In-Modal']"
        )

        self.product_link = (
            By.XPATH,
            "//a[contains(@href,'the-complete-snowboard')]"
        )

    def search_product(self, product_name):

        wait = WebDriverWait(self.driver, 10)

        icon = wait.until(
            EC.element_to_be_clickable(
                self.search_icon
            )
        )

        icon.click()

        search = wait.until(
            EC.visibility_of_element_located(
                self.search_box
            )
        )

        search.send_keys(product_name)

        search.send_keys(Keys.ENTER)

        wait.until(
            EC.presence_of_element_located(
                self.product_link
            )
        )

    def open_product(self):
        wait = WebDriverWait(self.driver, 15)

        product = wait.until(
            EC.presence_of_element_located(
                self.product_link
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            product
        )

        self.driver.execute_script(
            "arguments[0].click();",
            product
        )