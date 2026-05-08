from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.cart_page import CartPage


def test_search_and_add_to_cart(driver):

    login = LoginPage(driver)
    search = SearchPage(driver)
    cart = CartPage(driver)

    login.login_store()

    search.search_product("Snowboard")

    search.open_product()

    cart.add_product_to_cart()

    # Assertion
    assert cart.verify_cart_opened()

    # Screenshot
    driver.save_screenshot(
        "reports/test_execution_screenshot.png"
    )

    print("Test Passed Successfully")