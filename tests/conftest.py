import pytest

BASE_URL = "https://www.saucedemo.com"
INVENTORY_URL = f"{BASE_URL}/inventory.html"
LOCKED_OUT_ERROR = "Epic sadface: Sorry, this user has been locked out."

STANDARD_USER = {
    "username": "standard_user",
    "password": "secret_sauce",
}

LOCKED_OUT_USER = {
    "username": "locked_out_user",
    "password": "secret_sauce",
}


@pytest.fixture
def standard_user_credentials():
    return STANDARD_USER.copy()


@pytest.fixture
def locked_out_user_credentials():
    return LOCKED_OUT_USER.copy()
