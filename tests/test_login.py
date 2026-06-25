import pytest
from playwright.sync_api import Page, expect

from utils.constants import INVENTORY_URL, LOCKED_OUT_ERROR
from utils.helpers import InventoryPage, LoginPage, Navigation, login

@pytest.mark.smoke
def test_tc_001_standard_user_login(page: Page, standard_user_credentials):
    """
    TC-001: Standard User Login (SCN-001)
    Preconditions: User is on the login page with valid credentials.
    """
    login(
        page,
        standard_user_credentials["username"],
        standard_user_credentials["password"],
    )

    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator(InventoryPage.TITLE)).to_have_text("Products")

@pytest.mark.smoke
def test_tc_002_standard_user_logout(page: Page, standard_user_credentials):
    """
    TC-002: Standard User Logout (SCN-002)
    Preconditions: User is on the login page with valid credentials.
    """
    login(
        page,
        standard_user_credentials["username"],
        standard_user_credentials["password"],
    )

    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator(InventoryPage.TITLE)).to_have_text("Products")

    page.locator(Navigation.MENU_BUTTON).click()
    page.locator(Navigation.LOGOUT_LINK).click()

    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page.locator(LoginPage.USERNAME)).to_be_visible()
    expect(page.locator(LoginPage.PASSWORD)).to_be_visible()
    expect(page.locator(LoginPage.LOGIN_BUTTON)).to_be_visible()

@pytest.mark.smoke
@pytest.mark.xfail(reason="Known issue with locked_out_user")
def test_tc_003_locked_out_user_cannot_login(page: Page, locked_out_user_credentials):
    """
    TC-003: Locked-Out User Cannot Login (SCN-003)
    Preconditions: User is on the login page with locked-out credentials.
    """
    login(
        page,
        locked_out_user_credentials["username"],
        locked_out_user_credentials["password"],
    )

    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page.locator(LoginPage.ERROR)).to_have_text(LOCKED_OUT_ERROR)
