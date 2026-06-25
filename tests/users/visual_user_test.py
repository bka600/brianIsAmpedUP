import pytest
from playwright.sync_api import Page, expect

from utils.constants import INVENTORY_URL
from utils.helpers import InventoryPage, LoginPage, Navigation, login, check_visual_errors, ProductImage

@pytest.mark.xfail(reason="Known issue with visual_user")
def test_visual_user(page: Page, visual_user_credentials):

    login(
        page,
        visual_user_credentials["username"],
        visual_user_credentials["password"],
    )

    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator(InventoryPage.TITLE)).to_have_text("Products")

    ProductImage().check_for_duplicate_product_images(page)
    check_visual_errors(page)