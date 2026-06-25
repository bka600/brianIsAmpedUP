import pytest

from data.users import STANDARD_USER, LOCKED_OUT_USER, PROBLEM_USER, PERFORMANCE_GLITCH_USER, ERROR_USER, VISUAL_USER

@pytest.fixture
def standard_user_credentials():
    return STANDARD_USER.copy()

@pytest.fixture
def locked_out_user_credentials():
    return LOCKED_OUT_USER.copy()

@pytest.fixture
def problem_user_credentials():
    return PROBLEM_USER.copy()

@pytest.fixture
def performance_glitch_user_credentials():
    return PERFORMANCE_GLITCH_USER.copy()

@pytest.fixture
def error_user_credentials():
    return ERROR_USER.copy()

@pytest.fixture
def visual_user_credentials():
    return VISUAL_USER.copy()