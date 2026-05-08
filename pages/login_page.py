from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):

        self.driver = driver

        self.password_box = (
            By.ID,
            "password"
        )

        self.enter_button = (
            By.XPATH,
            "//button"
        )

    def login_store(self):

        # Open Website
        self.driver.get(
            "https://adnabu-store-assignment1.myshopify.com"
        )

        self.driver.maximize_window()

        wait = WebDriverWait(self.driver, 10)

        # Enter Password
        password = wait.until(
            EC.presence_of_element_located(
                self.password_box
            )
        )

        password.send_keys("AdNabuQA")

        # Click Enter Button
        self.driver.find_element(
            *self.enter_button
        ).click()