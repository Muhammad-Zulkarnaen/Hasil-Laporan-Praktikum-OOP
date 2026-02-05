# 🏪 TechMaster Inventory System

> Sistem Manajemen Inventaris Toko Elektronik berbasis Python OOP

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![OOP](https://img.shields.io/badge/Paradigm-OOP-green.svg)]()
[![Status](https://img.shields.io/badge/Status-Complete-success.svg)]()

## 📖 Tentang Proyek

**TechMaster** adalah sistem backend sederhana untuk mengelola inventaris toko elektronik. Program ini dibuat sebagai implementasi pembelajaran **Pemrograman Berorientasi Objek (OOP)** dengan menerapkan 4 pilar utama OOP secara lengkap.

### Fitur Utama:
- ✅ Manajemen stok Laptop dan Smartphone
- ✅ Perhitungan pajak otomatis (berbeda per kategori)
- ✅ Validasi data untuk keamanan
- ✅ Sistem transaksi pembelian
- ✅ Proteksi data sensitif

## 🎯 4 Pilar OOP yang Diimplementasikan

| Pilar | Implementasi |
|-------|-------------|
| **🔷 Abstraction** | Abstract Base Class `BarangElektronik` yang tidak bisa diinstansiasi |
| **🔒 Encapsulation** | Private attributes (`__stok`, `__harga_dasar`) dengan getter/setter |
| **🧬 Inheritance** | Class `Laptop` dan `Smartphone` mewarisi dari parent class |
| **🔄 Polymorphism** | Method sama, perilaku berbeda (pajak 10% vs 5%) |

## 🚀 Cara Menjalankan

```bash
# Clone atau download file
python techmaster_inventory.py
```

**Requirement:** Python 3.6 atau lebih tinggi (module `abc` sudah built-in)

## 💻 Contoh Output

```
=================================================
SISTEM MANAJEMEN INVENTARIS TECHMASTER
=================================================

--- SETUP DATA ---
Berhasil menambahkan stok ROG Zephyrus: 10 unit.
Gagal update stok iPhone 13! Stok tidak boleh negatif (-5).
Berhasil menambahkan stok iPhone 13: 20 unit.

--- STRUK TRANSAKSI ---
1. [LAPTOP] ROG Zephyrus | Proc: Ryzen 9
   Harga Dasar: Rp 20,000,000 | Pajak(10%): Rp 2,000,000
   Beli: 2 unit | Subtotal: Rp 44,000,000

2. [SMARTPHONE] iPhone 13 | Cam: 12MP
   Harga Dasar: Rp 15,000,000 | Pajak(5%): Rp 750,000
   Beli: 1 unit | Subtotal: Rp 15,750,000

----------------------------------------
TOTAL TAGIHAN: Rp 59,750,000
----------------------------------------
```

## 📁 Struktur Kode

```
techmaster_inventory.py
├── BarangElektronik (Abstract Class)
│   ├── __init__()
│   ├── get_stok() [Getter]
│   ├── tambah_stok() [Setter dengan validasi]
│   ├── tampilkan_detail() [Abstract Method]
│   └── hitung_harga_total() [Abstract Method]
│
├── Laptop (Child Class)
│   ├── Pajak: 10%
│   ├── Atribut: processor
│   └── Override methods
│
├── Smartphone (Child Class)
│   ├── Pajak: 5%
│   ├── Atribut: kamera
│   └── Override methods
│
└── proses_transaksi() [Fungsi Universal]
```

## 🔑 Konsep Kunci

### 1️⃣ Abstract Class
```python
from abc import ABC, abstractmethod

class BarangElektronik(ABC):
    @abstractmethod
    def tampilkan_detail(self):
        pass  # Wajib diimplementasi child class
```

### 2️⃣ Private Attributes
```python
def __init__(self, nama, harga_dasar, stok_awal):
    self.__stok = stok_awal  # Tidak bisa diakses langsung
```

### 3️⃣ Inheritance dengan super()
```python
class Laptop(BarangElektronik):
    def __init__(self, nama, harga_dasar, stok_awal, processor):
        super().__init__(nama, harga_dasar, stok_awal)
        self.processor = processor
```

### 4️⃣ Polymorphism
```python
# Satu fungsi, berbagai jenis objek
def proses_transaksi(daftar_barang):
    for barang, jumlah in daftar_barang:
        barang.tampilkan_detail()  # Berbeda per class!
```

## 🎓 Pembelajaran

Program ini mengajarkan:
- ✅ Cara merancang sistem OOP yang baik
- ✅ Melindungi data dengan enkapsulasi
- ✅ Menghindari duplikasi kode dengan inheritance
- ✅ Membuat kode yang fleksibel dengan polymorphism
- ✅ Best practices Python programming

## 🔧 Pengembangan Lanjutan

Ide untuk upgrade program:
- 📊 Tambah class **Tablet** atau **Smartwatch**
- 💾 Integrasi dengan **Database** (SQLite/MySQL)
- 🖥️ Buat **GUI** dengan Tkinter
- 💰 Sistem **Diskon** dan **Promo**
- 📈 **Laporan Penjualan** dengan visualisasi
- 👥 **Multi-user** dengan role Admin/Kasir

## 📚 Dokumentasi

Lihat `DOKUMENTASI_PROYEK.md` untuk penjelasan lengkap setiap konsep OOP yang digunakan.

## 👨‍💻 Pengerjaan

- **Proyek:** Tugas Modul OOP Python
- **Mata Pelajaran:** Koding dan Kecerdasan Artificial
- **Tingkat:** Kelas XI RPL - Fase F
- **Modul:** MGMP RPL - MOKLET 2026

## 📄 Lisensi

Proyek ini dibuat untuk keperluan edukasi pembelajaran OOP di SMK.

---

⭐ **Jika program ini membantu pembelajaran OOP Anda, jangan lupa berikan star!**

💬 **Ada pertanyaan?** Diskusikan dengan guru atau teman sebangku Anda.

---

**Made with ❤️ for learning OOP in Python**
