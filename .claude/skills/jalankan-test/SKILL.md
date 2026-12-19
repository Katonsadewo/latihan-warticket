---
name: jalankan-test
description: Jalankan test Playwright (pytest) proyek WarTicket lalu ringkas hasilnya. Gunakan saat diminta menjalankan test, mengecek apakah test hijau, atau mencari tahu kenapa test gagal.
---

# Jalankan test WarTicket

1. Tentukan cakupan dari permintaan user:
   - tidak disebut → semua test: `pytest -v`
   - file atau fitur tertentu → `pytest tests/test_<fitur>.py -v` atau `pytest -k <kata> -v`
   - hanya smoke → `pytest -m smoke -v`
2. Jalankan perintahnya dan tunggu sampai selesai.
3. Buat ringkasan dalam Bahasa Indonesia:
   - jumlah test lolos, gagal, dan dilewati
   - tabel test yang gagal: nama test, pesan error singkat, dan lokasi baris
4. Untuk setiap test yang gagal, analisis penyebab yang paling mungkin:
   - **locator** berubah atau tidak ditemukan
   - **timing** (elemen belum muncul)
   - **data** (stok habis, akun, kode ruang `WARTICKET_RUANG`)
   - **bug aplikasi** (terutama bila ruang dalam mode Regresi)
   Sebutkan trace yang bisa dibuka: `playwright show-trace test-results/<nama-test>/trace.zip`.
5. Jangan mengubah kode apa pun di langkah ini. Tawarkan perbaikan, dan tunggu persetujuan user.
