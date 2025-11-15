from selenium.webdriver.common.by import By

class InventoryLocators:
    addToCartBackpack = (By.ID, 'add-to-cart-sauce-labs-backpack')
    addToCartJacket = (By.ID, 'add-to-cart-sauce-labs-fleece-jacket')
    getBadgeView = (By.CLASS_NAME, 'shopping_cart_badge')
    cartLinkPage = (By.CLASS_NAME, 'shopping_cart_link')

class CheckoutFlowLocators:
    verifyCartPage = (By.XPATH, "//span[@data-test='title' and text()='Your Cart']")
    getCartItems = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    checkoutButton = (By.ID, 'checkout')
    verifyCheckoutPage = (By.XPATH, "//span[@data-test='title' and text()='Checkout: Your Information']")
    firstName = (By.ID, 'first-name')
    lastName = (By.ID, 'last-name')
    zipCode = (By.ID, 'postal-code')
    continueButton = (By.ID, 'continue')
    verifyOverviewPage = (By.XPATH, "//span[@data-test='title' and text()='Checkout: Overview']")
    getPaymentInfo = (By.XPATH, "//div[.='Payment Information:']")
    getPriceTotal = (By.XPATH, "//div[.='Price Total']")
    finishButton = (By.ID, 'finish')
    verifyCompletedOrder = (By.XPATH, "//h2[text()='Thank you for your order!']")