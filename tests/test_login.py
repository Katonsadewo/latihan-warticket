import re

import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

from conftest import warticket

def test_login(warticket: Page) -> None:
    #Validate button login
    expect(warticket.get_by_test_id("btnHeaderLogin")).to_be_visible()
    #Click button login
    warticket.get_by_test_id("btnHeaderLogin").click()  

    #Validate Login page
    expect(warticket.get_by_role("heading", name="Masuk ke WarTicket")).to_be_visible()
    expect(warticket.get_by_role("heading", name="Masuk", exact=True)).to_be_visible()

    #Input Email 
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").click()
    #Input Password
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    #Click button submit
    warticket.get_by_test_id("btnLoginSubmit").click()
    expect(warticket.get_by_test_id("btnHeaderProfile")).to_be_visible()
