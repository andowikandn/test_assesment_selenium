from pages.login import LoginPages
from pages.checkout import AddtoCartPages, CheckoutPages
import allure

allure.feature('Add To Cart Items')
def test_add_to_cart(browser):
    login = LoginPages(browser)
    inventory = AddtoCartPages(browser)
    checkout = CheckoutPages(browser)
    login.input_username('standard_user')
    login.input_password('secret_sauce')
    login.tap_login()
    inventory.addToCart_Backpack()
    inventory.addToCart_Jacket()
    inventory.verifyCartBadge()
    inventory.tapCartLink()
    checkout.verifyCartPage()

allure.feature('Checkout End to End')
def test_checkout_E2E(browser):
    test_add_to_cart(browser)
    checkout = CheckoutPages(browser)
    checkout.tap_checkout()
    checkout.verify_CheckoutPage()
    checkout.fill_FormCheckout('Budi','Pekerti','12345')
    checkout.tap_continue()
    checkout.verify_OverviewPage()
    checkout.tap_finish()
    checkout.verify_CompletedOrder()