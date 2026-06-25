import pytest
from playwright.sync_api import Page, expect

from utils.constants import INVENTORY_URL
from utils.helpers import InventoryPage, LoginPage, Navigation, login, VisualCheck, ProductImage

@pytest.mark.xfail(reason="Known issue with problem_user")
def test_problem_user(page: Page, problem_user_credentials):

    login(
        page,
        problem_user_credentials["username"],
        problem_user_credentials["password"],
    )

    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator(InventoryPage.TITLE)).to_have_text("Products")

    VisualCheck().check_visual_errors(page)
    ProductImage().check_for_duplicate_product_images(page)