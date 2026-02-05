# 🏪 Sistem Manajemen Inventaris TechMaster

> Implementasi 4 Pilar OOP untuk sistem backend toko elektronik

---

## 📖 Tentang Proyek

Sistem backend sederhana untuk mengelola inventaris Laptop dan Smartphone di toko elektronik "TechMaster". Program ini menerapkan **4 Pilar OOP** secara lengkap: Abstraction, Encapsulation, Inheritance, dan Polymorphism.

---

## ✅ Implementasi 4 Pilar OOP

### 1. Abstraction
- Abstract Base Class `BarangElektronik` menggunakan modul `abc`
- Tidak bisa diinstansiasi langsung
- Memiliki abstract method: `tampilkan_detail()` dan `hitung_harga_total()`

### 2. Encapsulation  
- Private attributes: `__stok` dan `__harga_dasar`
- Getter: `get_stok()` dan `get_harga_dasar()`
- Setter dengan validasi: `tambah_stok()` (menolak nilai negatif)

### 3. Inheritance
- `Laptop` dan `Smartphone` mewarisi `BarangElektronik`
- Laptop: pajak 10%, atribut `processor`
- Smartphone: pajak 5%, atribut `kamera`

### 4. Polymorphism
- Method `tampilkan_detail()` dan `hitung_harga_total()` di-override dengan implementasi berbeda
- Fungsi `proses_transaksi()` dapat memproses berbagai jenis objek

---

## 💻 Output Program

```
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

---

## 🚀 Cara Menjalankan

```bash
python techmaster_inventory.py
```

**Requirement:** Python 3.6+ (modul `abc` sudah built-in)

---

## 📁 File yang Tersedia

1. **techmaster_inventory.py** - Program utama
2. **DOKUMENTASI_PROYEK.md** - Penjelasan lengkap implementasi
3. **README.md** - Dokumen ini

---

## 🎯 Fitur Utama

- ✅ Manajemen stok dengan validasi
- ✅ Perhitungan pajak otomatis (berbeda per kategori)
- ✅ Sistem transaksi pembelian
- ✅ Proteksi data sensitif dengan encapsulation
- ✅ Kode terstruktur dan mudah dikembangkan

---

**Status:** ✅ SELESAI
