import re

import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

from conftest import warticket

def test_pesanan_saya_terbuka(sudah_login: Page) -> None:
    warticket = sudah_login
    #Continue to checkout
    expect(warticket.get_by_role("heading", name="Amankan tiket konser")).to_be_visible()

    #Search Concert
    warticket.get_by_test_id("inputHomeSearch").fill("harmoni nusantara")
    warticket.get_by_test_id("inputHomeSearch").press("Enter")
    warticket.get_by_test_id("btnHomeSearch").click()
    expect(warticket.get_by_test_id("konser-harmoni-nusantara")).to_be_visible()

    #choose concert lentera akustik
    warticket.get_by_test_id("konser-harmoni-nusantara").click()
    expect(warticket.get_by_test_id("txtDetailTitle")).to_be_visible()

    #serach category concert
    warticket.get_by_test_id("inputDetailCategorySearch").fill("Cat 3")
    expect(warticket.get_by_test_id("kategori-cat3")).to_be_visible()
    warticket.get_by_test_id("kategori-cat3").get_by_text("Rp750.000").click()

    #Choose category concert
    warticket.get_by_test_id("kategori-cat3").click()

    #Input quantity
    expect(warticket.get_by_test_id("txtCheckoutSummary")).to_be_visible()
    expect(warticket.get_by_role("heading", name="Checkout")).to_be_visible()
    warticket.get_by_test_id("inputCheckoutQuantity").click()
    warticket.get_by_test_id("inputCheckoutQuantity").fill("2")
    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_be_visible()

    #warticket.get_by_text("Segera dibuka Penjualan tiket belum dibuka Pilih Kategori Klik salah satu").click()
    warticket.get_by_test_id("btnCheckoutSubmit").click()
    
    #Checkout
    expect(warticket.get_by_role("link", name="Lihat Pesanan Saya →")).to_be_visible()
    warticket.get_by_role("link", name="Lihat Pesanan Saya →").click()
    warticket.get_by_test_id("pesanan-WT-0002").get_by_test_id("badgeOrderStatus").click()
    expect(warticket.get_by_test_id("pesanan-WT-0002")).to_be_visible()
    warticket.get_by_test_id("pesanan-WT-0002").click()
    warticket.get_by_test_id("btnOrderPay").click()
    expect(warticket.get_by_test_id("pesanan-WT-0002").get_by_test_id("badgeOrderStatus")).to_be_visible()

