from playwright.sync_api import Page, expect

from utils.rupiah import ke_angka, ke_rupiah

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.input_jumlah = page.get_by_label("Jumlah Tiket")
        self.total = page.locator("#total")

    def isi_jumlah(self, jumlah: int):
            self.input_jumlah.fill(str(jumlah))

    def get_total(self) -> int:
        return ke_angka(self.total.inner_text())

    def should_have_total(self, total: str):
            expect(self.total).to_have_text(total)

    def should_total_equal_harga_x_jumlah(self, harga: int, jumlah: int):
            diharapkan = harga * jumlah
            expect(self.total).to_have_text(ke_rupiah(diharapkan))
            aktual = self.get_total()
            assert aktual == diharapkan, (
                f"Total salah: {jumlah} x {ke_rupiah(harga)} = {ke_rupiah(diharapkan)}, "
                f"tapi tampil {ke_rupiah(aktual)}"
            )
            print(f"✅ Total benar: {jumlah} x {ke_rupiah(harga)} = {ke_rupiah(aktual)}")

    