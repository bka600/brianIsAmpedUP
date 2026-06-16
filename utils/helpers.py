from playwright.sync_api import Page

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
