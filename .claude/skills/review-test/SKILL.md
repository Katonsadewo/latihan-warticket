---
name: review-test
description: Audit kualitas test Playwright (pytest) di proyek WarTicket. Gunakan saat diminta me-review test, mencari test yang "lolos palsu", atau mengecek apakah test sudah mengikuti aturan di CLAUDE.md.
---

# Review kualitas test

Tujuannya menemukan test yang terlihat hijau tapi tidak benar-benar menguji apa pun, dan test yang rapuh.

1. Tentukan cakupan: file atau folder yang disebut user. Kalau tidak disebut, review semua file di `tests/` dan `pages/`.
2. Baca setiap file, lalu cek poin berikut:
   - **Assertion hilang**: test tanpa `expect(...)` atau `assert`, atau memanggil method yang mengembalikan `bool`
     (mis. `is_profile_visible()`) tanpa dibungkus `assert`. Ini prioritas tertinggi karena test selalu lolos.
   - **Assertion lemah**: hanya mengecek elemen tampil, padahal seharusnya mengecek nilai (teks, total, status).
   - **Waktu tunggu manual**: `time.sleep()` atau `wait_for_timeout()`.
   - **Locator rapuh**: CSS/XPath panjang, index (`.nth()`, `.first`) tanpa alasan, atau teks yang mudah berubah,
     padahal ada `data-testid`.
   - **Locator di file test**: locator yang seharusnya disimpan di Page Object.
   - **Import tidak perlu**: `from conftest import ...` atau `from pytest_playwright.pytest_playwright import page`.
   - **Isi file tidak sesuai nama**: mis. test positif di file `*_negative.py`, atau file test kosong.
   - **Skenario kurang**: fitur yang hanya punya happy path, tanpa negatif atau edge case.
   - **Data rahasia**: nilai `WARTICKET_RUANG` atau kredensial selain akun uji publik tertulis di kode.
3. Laporkan dalam Bahasa Indonesia sebagai tabel:

   | Prioritas | File:baris | Masalah | Dampak | Saran perbaikan |

   Urutkan dari prioritas Tinggi (test tidak bisa gagal) ke Rendah (kerapian).
4. Tutup dengan ringkasan satu kalimat: berapa test yang berisiko "lolos palsu".
5. **Jangan mengubah file apa pun.** Tawarkan perbaikan per poin dan tunggu persetujuan user.
