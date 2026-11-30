import re

from conftest import warticket
from playwright.sync_api import Page, expect
from utils.rupiah import ke_angka, ke_rupiah

class KonserPage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.get_by_test_id("inputHomeSearch")
        self.search_button = page.get_by_test_id("btnHomeSearch")
        self.konser_harmoni_nusantara = page.get_by_test_id("konser-harmoni-nusantara")
        self.detail_title = page.get_by_test_id("txtDetailTitle")
        self.category_search_input = page.get_by_test_id("inputDetailCategorySearch")
        self.kategori_cat3 = page.get_by_test_id("kategori-cat3")
        self.checkout_summary = page.get_by_test_id("txtCheckoutSummary")
        self.checkout_heading = page.get_by_role("heading", name="Checkout")
        self.checkout_quantity_input = page.get_by_test_id("inputCheckoutQuantity")
        self.checkout_total_text = page.get_by_test_id("txtCheckoutTotal")
        self.checkout_submit_button = page.get_by_test_id("btnCheckoutSubmit")
        
    def search_konser(self, query: str):
        self.search_input.fill(query)
        self.search_input.press("Enter")
        self.search_button.click()
        expect(self.konser_harmoni_nusantara).to_be_visible()

    def choose_konser(self):   
        self.konser_harmoni_nusantara.click()
        expect(self.detail_title).to_be_visible()

    def search_category(self, category: str):
        self.category_search_input.fill(category)
        expect(self.kategori_cat3).to_be_visible()
        self.kategori_cat3.get_by_text("Rp750.000").click()

    def choose_category(self):
        self.kategori_cat3.click()

    def input_quantity(self, quantity: str):
        expect(self.checkout_summary).to_be_visible()
        expect(self.checkout_heading).to_be_visible()
        self.checkout_quantity_input.click()
        self.checkout_quantity_input.fill(quantity)
        expect(self.checkout_total_text).to_be_visible()

    def submit_checkout(self):
        self.checkout_submit_button.click()

    def buka_konser(self, slug: str):
        self.page.get_by_test_id(f"konser-{slug}").click()

    def pilih_kategori(self, kategori: str):
        self.kartu_kategori(kategori).click()
  
    def get_harga(self, kategori: str) -> int:
        """Ambil harga tiket dari kartu kategori, mis. 'Rp2.500.000' -> 2500000."""
        teks_harga = self.kartu_kategori(kategori).get_by_text(re.compile(r"Rp[\d.]+")).first.inner_text()
        return ke_angka(teks_harga)

    def kartu_kategori(self, kategori: str):
        return self.page.get_by_test_id(f"kategori-{kategori}")

