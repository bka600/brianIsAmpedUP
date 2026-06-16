from playwright.sync_api import Page, expect

from utils.constants import INVENTORY_URL
from utils.helpers import InventoryPage, LoginPage, Navigation, login

def test_tc_010_standard_user_checkout(page: Page, problem_user_credentials):
    """
    TC-010: Standard User Checkout (SCN-010)
    Preconditions: User is on the login page with valid credentials.
    """
    login(
        page,
        problem_user_credentials["username"],
        problem_user_credentials["password"],
    )

    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator(InventoryPage.TITLE)).to_have_text("Products")

    page.locator("[data-test=\"add-to-cart-sauce-labs-backpack\"]").click()
    page.locator("[data-test=\"shopping-cart-link\"]").click()
    page.locator("[data-test=\"checkout\"]").click()
    page.locator("[data-test=\"firstName\"]").click()
    page.locator("[data-test=\"firstName\"]").fill("Butch")
    page.locator("[data-test=\"firstName\"]").press("Tab")
    page.locator("[data-test=\"lastName\"]").fill("Jones")
    # The test fails here because the last name is not filled in due to a bug in the application.
    page.locator("[data-test=\"lastName\"]").press("Tab")
    page.locator("[data-test=\"postalCode\"]").fill("30015")
    page.locator("[data-test=\"continue\"]").click()
    page.locator("[data-test=\"finish\"]").click()
    page.locator("[data-test=\"back-to-products\"]").click()