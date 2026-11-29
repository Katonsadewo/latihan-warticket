import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

WARTICKET = "https://padepokanqa.com/warticket"
RUANG = os.getenv("WARTICKET_RUANG", "")  # ruang pribadimu (mode Bersih/Regresi diatur di Automation Testing)


@pytest.fixture
def warticket(page: Page) -> Page:
    """Membuka beranda WarTicket di ruang latihanmu."""
    page.goto(f"{WARTICKET}?ruang={RUANG}" if RUANG else WARTICKET)
    return page

@pytest.fixture
def sudah_login(warticket: Page) -> Page:
    warticket.get_by_role("link", name="Masuk").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_role("button", name="Masuk").click()
    return warticket