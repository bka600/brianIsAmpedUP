import pytest

from data.users import STANDARD_USER, LOCKED_OUT_USER, PROBLEM_USER

@pytest.fixture
def standard_user_credentials():
    return STANDARD_USER.copy()

@pytest.fixture
def locked_out_user_credentials():
    return LOCKED_OUT_USER.copy()

@pytest.fixture
def problem_user_credentials():
    return PROBLEM_USER.copy()