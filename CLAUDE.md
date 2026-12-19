# CLAUDE.md — Latihan Automation WarTicket

Proyek automation testing UI untuk aplikasi latihan **WarTicket** (https://padepokanqa.com/warticket),
dibuat dengan **Python + pytest + Playwright** memakai pola **Page Object Model**.
Bahasa kode, nama test, dan komentar: **Bahasa Indonesia** (ikuti gaya yang sudah ada).

## Perintah penting

```bash
# setup (sekali saja)
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt python-dotenv
playwright install chromium

# menjalankan test
pytest                              # semua test, headless
pytest -v                           # tampilkan nama setiap test
pytest --headed --slowmo 500        # lihat browser, gerakan diperlambat
pytest tests/test_login.py          # satu file
pytest tests/test_login.py::test_login   # satu test
pytest -k checkout                  # test yang namanya memuat "checkout"
pytest -m smoke                     # hanya test bertanda @pytest.mark.smoke

# debug test yang gagal
playwright show-trace test-results/<nama-test>/trace.zip
```

Selalu jalankan test yang terkait setelah mengubah kode, dan tunjukkan hasilnya sebelum menyatakan selesai.

## Struktur proyek

```text
conftest.py        fixture bersama: `warticket` (buka beranda) dan `sudah_login` (sudah login sebagai Budi)
pytest.ini         opsi default: chromium, screenshot & trace hanya saat gagal
pages/             Page Object, satu kelas per halaman (LoginPage, KonserPage, CheckoutPage)
tests/             file test, satu file per halaman / fitur (test_<fitur>.py)
utils/rupiah.py    helper format uang: ke_angka("Rp2.500.000") -> 2500000, ke_rupiah(2500000) -> "Rp2.500.000"
.github/workflows/tests.yml   CI GitHub Actions: jalan di push/PR ke main, bisa pilih marker & browser
```

## Lingkungan

- `WARTICKET_RUANG` = kode ruang latihan pribadi (data akun, stok, pesanan dipisah per ruang).
  Simpan di `.env` secara lokal dan di GitHub Secrets untuk CI. **Jangan pernah** menulis nilainya di kode atau commit.
- Akun uji publik: `budi@warticket.test` / `Budi12345`.
- Mode ruang: **Bersih** (tanpa bug) atau **Regresi** (ada bug yang sengaja ditanam). Test yang gagal di mode
  Regresi bisa jadi menemukan bug, bukan test-nya yang salah: laporkan dulu, jangan langsung "memperbaiki" test.

## Aturan menulis test

1. **Locator**: utamakan `get_by_test_id(...)`, lalu `get_by_role(...)` / `get_by_label(...)`.
   Hindari CSS/XPath panjang. Simpan locator di Page Object, bukan di file test.
2. **Page Object**: method aksi diberi nama kerja (`login`, `pilih_kategori`, `isi_jumlah`);
   method verifikasi diawali `should_...` dan memakai `expect(...)` di dalamnya.
3. **Setiap test wajib punya assertion yang benar-benar bisa gagal.** Pakai `expect(...)` dari Playwright
   (auto-wait). Method yang hanya mengembalikan `bool` (mis. `is_profile_visible()`) harus dibungkus
   `assert`, kalau tidak test selalu lolos.
4. **Jangan pakai `time.sleep()`**; andalkan auto-wait dari `expect` dan locator.
5. Gunakan fixture `warticket` atau `sudah_login` dari `conftest.py`. Fixture tidak perlu di-import;
   pytest menemukannya otomatis.
6. Data uji berulang pakai `@pytest.mark.parametrize` (contoh: `test_total_per_kategori`).
7. Untuk setiap fitur, tulis skenario **positif, negatif, dan edge case** (input kosong, nilai 0, batas atas).
8. Tandai test kritis dengan `@pytest.mark.smoke`.
9. Uang selalu dibandingkan lewat `utils/rupiah.py`, bukan string yang ditulis manual di banyak tempat.

## Catatan teknis yang sudah diketahui (perbaiki bila menyentuh area ini)

- `tests/test_login.py`: `login.is_profile_visible()` dan `login.is_error_visible()` dipanggil tanpa `assert`,
  jadi kedua test tidak bisa gagal.
- Beberapa file meng-import `from conftest import warticket` dan
  `from pytest_playwright.pytest_playwright import page`. Ini tidak perlu dan sebaiknya dihapus.
- `tests/test_login_negative.py` juga berisi test positif (pesanan, header, pencarian); sebaiknya dipindah
  ke file yang sesuai.
- `LoginPage` punya dua atribut untuk locator yang sama (`button_login` dan `login_button`).
- `conftest.py` meng-import `load_dotenv` tapi belum memanggilnya, dan `python-dotenv` belum ada di
  `requirements.txt` (CI meng-install-nya sendiri).
- `tests/test_beranda.py` masih kosong.

## Cara kerja yang diharapkan

1. Sebelum mengubah kode, jelaskan rencana singkat dan file yang akan diubah.
2. Ubah sekecil mungkin; satu perubahan, satu tujuan.
3. Jalankan test terkait, tampilkan ringkasan hasilnya (lolos / gagal + alasan).
4. Jangan menghapus atau melemahkan assertion hanya supaya test jadi hijau.
