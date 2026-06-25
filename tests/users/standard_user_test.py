import pytest
from playwright.sync_api import Page, expect

from utils.constants import INVENTORY_URL
from utils.helpers import InventoryPage, LoginPage, Navigation, login, check_visual_errors, ProductImage
from utils.locators import Locators

@pytest.mark.regression
def test_standard_user(page: Page, standard_user_credentials):
    login(
        page,
        standard_user_credentials["username"],
        standard_user_credentials["password"],
    )

    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator(InventoryPage.TITLE)).to_have_text("Products")
    print("Standard User Login: PASSED")

    check_visual_errors(page)
    ProductImage().check_for_duplicate_product_images(page)

    page.locator("[data-test=\"add-to-cart-sauce-labs-backpack\"]").click()
    page.locator(Locators.CART).click()
    page.locator("[data-test=\"remove-sauce-labs-backpack\"]").click()
    page.locator(Locators.CONTINUE_SHOPPING).click()
    page.locator("[data-test=\"add-to-cart-sauce-labs-bolt-t-shirt\"]").click()
    page.locator("[data-test=\"add-to-cart-test.allthethings()-t-shirt-(red)\"]").click()
    page.locator(Locators.CART).click()
    page.locator(Locators.CHECKOUT).click()
    page.locator(Locators.FNAME).fill("Test")
    page.locator(Locators.LNAME).fill("Ing")
    page.locator(Locators.POSTAL_CODE).fill("30015")
    page.locator(Locators.CONTINUE).click()
    page.locator(Locators.FINISH).click()
    print("Standard User Checkout: PASSED")
    page.locator(Locators.BURGER).click()
    page.locator(Locators.LOGOUT).click()
    print("Standard User Logout: PASSED")
    print("Overall Standard User Test: PASSED")