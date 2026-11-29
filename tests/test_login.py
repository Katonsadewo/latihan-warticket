import re

from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
from pages.login_page import LoginPage

from conftest import warticket

PASSWORD = "Budi12345"
WRONG_PASSWORD = "SalahPassword"

def test_login(warticket: Page) -> None:
    login = LoginPage(warticket)
    login.open_login_page()
    login.login("budi@warticket.test", PASSWORD)
    login.is_profile_visible()

def test_login_negative(warticket: Page) -> None:
    login = LoginPage(warticket)
    login.open_login_page()
    login.login("budi@warticket.test", WRONG_PASSWORD)
    login.is_error_visible()

   