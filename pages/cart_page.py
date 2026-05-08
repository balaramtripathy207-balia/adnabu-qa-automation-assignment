from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class CartPage:

    def __init__(self, driver):
        self.driver = driver

        # Add To Cart Button
        self.add_to_cart_button = (
            By.XPATH,
            "//button[contains(@name,'add')]"
        )

        self.cart_title = (
            By.XPATH,
            "//h2[contains(text(),'Your cart')]"
        )

    def add_product_to_cart(self):
        wait = WebDriverWait(self.driver, 20)

        add_button = wait.until(
            EC.presence_of_element_located(
                self.add_to_cart_button
            )
        )

        # Scroll To Button
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            add_button
        )

        # JS Click
        self.driver.execute_script(
            "arguments[0].click();",
            add_button
        )

    def verify_cart_opened(self):
        wait = WebDriverWait(self.driver, 10)

        return wait.until(
            EC.visibility_of_element_located(
                self.cart_title
            )
        ).is_displayed()
