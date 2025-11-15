from locators.checkout import InventoryLocators, CheckoutFlowLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class AddtoCartPages:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def addToCart_Backpack(self):
        with allure.step('Add to cart backpack item'):
            self.wait.until(
                EC.element_to_be_clickable((InventoryLocators.addToCartBackpack))
            ).click()

    def addToCart_Jacket(self):
        with allure.step('Add to cart jacket item'):
            self.wait.until(
                EC.element_to_be_clickable((InventoryLocators.addToCartJacket))
            ).click()
    
    def verifyCartBadge(self):
        with allure.step('Verify view badge increase'):
            self.wait.until(
                EC.presence_of_element_located((InventoryLocators.getBadgeView))
            ).is_displayed()

    def tapCartLink(self):
        with allure.step('Click cart badge link'):
            self.wait.until(
                EC.element_to_be_clickable((InventoryLocators.cartLinkPage))
            ).click()
    
class CheckoutPages:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def verifyCartPage(self):
        with allure.step('Verify cart page the item products'):
            assert self.wait.until(
                EC.presence_of_element_located((CheckoutFlowLocators.verifyCartPage))
            ).is_displayed()

            assert self.wait.until(
                EC.presence_of_element_located((CheckoutFlowLocators.getCartItems))
            ).is_displayed()

    def tap_checkout(self):
        with allure.step('Click checkout button'):
            self.wait.until(
                EC.element_to_be_clickable((CheckoutFlowLocators.checkoutButton))
            ).click()

    def verify_CheckoutPage(self):
        with allure.step('Verify checkout page'):
            self.wait.until(
                EC.visibility_of_element_located((CheckoutFlowLocators.verifyCheckoutPage))
            ).is_displayed()

    def fill_FormCheckout(self, first: str, last: str, zipcode: str):
        with allure.step('Fill checkout form'):
            self.wait.until(
                EC.presence_of_element_located(CheckoutFlowLocators.firstName)
            ).send_keys(first)
            self.wait.until(
                EC.presence_of_element_located(CheckoutFlowLocators.lastName)
            ).send_keys(last)
            self.wait.until(
                EC.presence_of_element_located(CheckoutFlowLocators.zipCode)
            ).send_keys(zipcode)

    def tap_continue(self):
        with allure.step('Click continue button'):
            self.wait.until(
                EC.element_to_be_clickable((CheckoutFlowLocators.continueButton))
            ).click()

    def verify_OverviewPage(self):
        with allure.step('Verify overview page'):
            self.wait.until(
                EC.visibility_of_element_located((CheckoutFlowLocators.verifyOverviewPage))
            ).is_displayed()
            self.wait.until(
                EC.visibility_of_element_located((CheckoutFlowLocators.getPaymentInfo))
            ).is_displayed()
            self.wait.until(
                EC.visibility_of_element_located((CheckoutFlowLocators.getPriceTotal))
            ).is_displayed()

    def tap_finish(self):
        with allure.step('Click finish button'):
            self.wait.until(
                EC.element_to_be_clickable((CheckoutFlowLocators.finishButton))
            ).click()
    
    def verify_CompletedOrder(self):
        with allure.step('Verify completed the order thank you'):
            self.wait.until(
                EC.visibility_of_element_located((CheckoutFlowLocators.verifyCompletedOrder))
            ).is_displayed()