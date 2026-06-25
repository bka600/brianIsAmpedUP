from playwright.sync_api import Page

from utils import locators

BASE_URL = "https://www.saucedemo.com"


class LoginPage:
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR = "[data-test='error']"


class InventoryPage:
    TITLE = ".title"


class Navigation:
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"


def login(page: Page, username: str, password: str) -> None:
    page.goto(BASE_URL)
    page.locator(LoginPage.USERNAME).fill(username)
    page.locator(LoginPage.PASSWORD).fill(password)
    page.locator(LoginPage.LOGIN_BUTTON).click()


# class VisualCheck:

def check_visual_errors(page: Page):
    failure_elements = page.locator('[class*="failure"]')
    count = failure_elements.count()
    assert count == 0, f"Visual User Test FAILED: {count} failure element(s) found"
    print("User Visual Check: PASSED")



class ProductImage:

    def check_for_duplicate_product_images(self, page: Page):

        images = page.locator(".inventory_item_img img")
        count = images.count()
        src_list = []
        for i in range(count):
            src = images.nth(i).get_attribute("src")
            src_list.append(src)
        unique_srcs = set(src_list)
        assert len(src_list) == len(unique_srcs), (
            f"Duplicate image sources detected.\n"
            f"Total images: {len(src_list)}\n"
            f"Unique images: {len(unique_srcs)}"
        )
        print("All inventory images are unique.")
