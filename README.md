# 💊 DoseConvert: Medical Dosage Converter

DoseConvert adalah proyek Python sederhana yang dirancang untuk membantu tenaga medis (seperti dokter di IGD atau perawat) dalam menghitung dosis total obat dan volume sediaan cair (sirup/injeksi) secara presisi berdasarkan berat badan pasien. 

Proyek ini dibuat sebagai bagian dari portofolio saya untuk menjembatani ilmu klinis kedokteran dengan dunia *Health-Tech*.

## 🚀 Fitur
* **Kalkulator Dosis Total:** Menghitung kebutuhan miligram (mg) obat berdasarkan berat badan pasien (kg).
* **Kalkulator Volume Obat:** Mengonversi dosis total menjadi volume cairan (mL) berdasarkan kekuatan sediaan obat yang tersedia di lapangan.
* **Alur Kerja Fleksibel (Smart Triase Logics):** Menggunakan optimasi percabangan `if-elif` untuk meminimalkan *human error* dan *double input* saat dokter belum mengetahui dosis total pasien.

## 🛠️ Tech Stack
* **Language:** Python 3
* **Concepts Used:** Conditional Statements (`if`, `elif`, `else`), Nested Logic, Dynamic Variables.

## 📖 Cara Menjalankan
1. Clone repositori ini.
2. Jalankan file via terminal: `python dose_convert.py`
