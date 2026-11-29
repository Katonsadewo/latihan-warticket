import re

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_judul_beranda(warticket: Page) -> None:
    # Modul 1: contoh test yang sudah hijau. Tambahkan test-mu di file baru di folder tests/.
    expect(warticket).to_have_title(re.compile("WarTicket"))
