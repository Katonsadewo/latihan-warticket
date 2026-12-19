---
name: tambah-test
description: Buat test Playwright (pytest) baru untuk fitur WarTicket mengikuti pola Page Object di proyek ini. Gunakan saat diminta menambah test, membuat skenario baru, atau menguji fitur yang belum punya test.
---

# Tambah test baru

1. **Pahami fitur dulu.** Tanyakan atau simpulkan: halaman apa, aksi user apa, dan hasil yang diharapkan.
   Kalau requirement-nya ambigu, tanyakan ke user sebelum menulis kode.
2. **Susun daftar skenario** dan tunjukkan ke user sebelum menulis kode:
   - positif (alur normal berhasil)
   - negatif (input salah, kosong, tidak diizinkan)
   - edge case (nilai 0, batas atas, karakter khusus, klik ganda)
   Tandai 1–2 skenario paling penting sebagai `@pytest.mark.smoke`.
3. **Page Object**:
   - Pakai kelas yang sudah ada di `pages/` bila halamannya sama; kalau belum ada, buat `pages/<nama>_page.py`.
   - Locator disimpan sebagai atribut di `__init__`, utamakan `get_by_test_id(...)`.
   - Method aksi memakai nama kerja (`isi_jumlah`, `pilih_kategori`); method verifikasi diawali `should_...`
     dan memakai `expect(...)` di dalamnya.
4. **File test** di `tests/test_<fitur>.py`:
   - Pakai fixture `warticket` atau `sudah_login`; jangan import fixture dari `conftest`.
   - Setiap test harus punya assertion yang bisa gagal.
   - Data berulang memakai `@pytest.mark.parametrize`.
   - Uang dibandingkan lewat `utils/rupiah.py`.
   - Nama test dan docstring dalam Bahasa Indonesia, menjelaskan perilaku yang diuji.
   - Jangan pakai `time.sleep()`.
5. **Jalankan** test yang baru: `pytest tests/test_<fitur>.py -v`.
6. **Buktikan test bisa gagal**: untuk satu test, ubah sementara nilai yang diharapkan, jalankan, pastikan merah,
   lalu kembalikan. Sebutkan hasilnya ke user.
7. Laporkan: file yang dibuat/diubah, daftar test beserta hasilnya, dan skenario yang belum tercakup.
   Kalau test gagal dan ruang dalam mode **Regresi**, laporkan sebagai kemungkinan bug aplikasi, jangan
   melemahkan assertion.
