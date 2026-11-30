import re

from pages.konser_page import KonserPage
from pages.checkout_page import CheckoutPage
import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
from utils.rupiah import ke_angka, ke_rupiah

from conftest import warticket

@pytest.mark.parametrize(
    "kategori, jumlah, total",
    [
        ("cat1", 1, "Rp2.500.000"),
        ("cat2", 2, "Rp3.000.000"),
        ("cat3", 3, "Rp2.250.000"),
    ],
)

def test_total_per_kategori(sudah_login: Page, kategori: str, jumlah: int, total: str) -> None:
    konser = KonserPage(sudah_login)
    checkout = CheckoutPage(sudah_login)

    konser.buka_konser("harmoni-nusantara")
    konser.pilih_kategori(kategori)
    checkout.isi_jumlah(jumlah)
    checkout.should_have_total(total)
    checkout.should_total_equal_harga_x_jumlah(konser.get_harga(kategori), jumlah)


def test_submit_checkout(sudah_login: Page) -> None:
    choose_concert = KonserPage(sudah_login)
    #Search Concert
    choose_concert.search_konser("harmoni nusantara")
    choose_concert.choose_konser()
    choose_concert.search_category("Cat 3")
    choose_concert.choose_category()
    choose_concert.input_quantity("2")
    choose_concert.submit_checkout()


"""def test_pesanan_saya_terbuka(sudah_login: Page) -> None:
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
    #Click by Indexing
    warticket.get_by_test_id("btnOrderPay").first.click()"""
    
