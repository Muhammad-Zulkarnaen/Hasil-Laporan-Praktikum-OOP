"""
Sistem Manajemen Inventaris TechMaster
Proyek OOP Python - Kelas XI RPL

Program ini menerapkan 4 Pilar OOP:
1. Abstraction - Menggunakan Abstract Base Class
2. Encapsulation - Mengamankan data dengan private attributes
3. Inheritance - Pewarisan dari BarangElektronik ke Laptop dan Smartphone
4. Polymorphism - Method yang sama dengan implementasi berbeda
"""

from abc import ABC, abstractmethod


# ========== ABSTRACTION ==========
# Abstract Class sebagai blueprint utama
class BarangElektronik(ABC):
    """
    Class abstrak untuk semua barang elektronik.
    Tidak bisa diinstansiasi langsung, hanya sebagai template.
    """
    
    def __init__(self, nama, harga_dasar, stok_awal):
        """
        Constructor untuk inisialisasi barang elektronik.
        
        Args:
            nama: Nama produk
            harga_dasar: Harga dasar sebelum pajak
            stok_awal: Jumlah stok awal
        """
        self.nama = nama
        # ENCAPSULATION: Atribut private untuk keamanan data
        self.__harga_dasar = harga_dasar
        self.__stok = stok_awal
    
    # GETTER untuk melihat stok (read-only dari luar)
    def get_stok(self):
        """Mengembalikan jumlah stok saat ini"""
        return self.__stok
    
    # GETTER untuk melihat harga dasar
    def get_harga_dasar(self):
        """Mengembalikan harga dasar produk"""
        return self.__harga_dasar
    
    # SETTER dengan validasi untuk mengubah stok
    def tambah_stok(self, jumlah):
        """
        Menambah stok dengan validasi.
        
        Args:
            jumlah: Jumlah stok yang akan ditambahkan
        
        Returns:
            Boolean: True jika berhasil, False jika gagal
        """
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
            return False
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")
            return True
    
    def kurangi_stok(self, jumlah):
        """
        Mengurangi stok saat terjadi pembelian.
        
        Args:
            jumlah: Jumlah barang yang dibeli
        
        Returns:
            Boolean: True jika berhasil, False jika stok tidak cukup
        """
        if jumlah > self.__stok:
            print(f"Stok {self.nama} tidak mencukupi! (Tersedia: {self.__stok}, Diminta: {jumlah})")
            return False
        self.__stok -= jumlah
        return True
    
    # ABSTRACT METHOD - Wajib diimplementasikan oleh child class
    @abstractmethod
    def tampilkan_detail(self):
        """Method untuk menampilkan detail produk (harus dioverride)"""
        pass
    
    @abstractmethod
    def hitung_harga_total(self, jumlah):
        """
        Method untuk menghitung harga total termasuk pajak (harus dioverride)
        
        Args:
            jumlah: Jumlah barang yang dibeli
        
        Returns:
            float: Total harga termasuk pajak
        """
        pass


# ========== INHERITANCE & POLYMORPHISM ==========
# Class Laptop mewarisi BarangElektronik
class Laptop(BarangElektronik):
    """Class untuk produk Laptop dengan pajak 10%"""
    
    def __init__(self, nama, harga_dasar, stok_awal, processor):
        """
        Constructor Laptop.
        
        Args:
            nama: Nama laptop
            harga_dasar: Harga dasar laptop
            stok_awal: Stok awal
            processor: Jenis processor (contoh: "Intel i7")
        """
        # Memanggil constructor parent class
        super().__init__(nama, harga_dasar, stok_awal)
        self.processor = processor
        self.pajak_persen = 10  # Pajak khusus laptop: 10%
    
    # POLYMORPHISM: Override method tampilkan_detail
    def tampilkan_detail(self):
        """Menampilkan detail laptop"""
        harga_dasar = self.get_harga_dasar()
        pajak = harga_dasar * self.pajak_persen / 100
        return (f"[LAPTOP] {self.nama} | Proc: {self.processor}\n"
                f" Harga Dasar: Rp {harga_dasar:,} | Pajak({self.pajak_persen}%): Rp {pajak:,.0f}")
    
    # POLYMORPHISM: Override method hitung_harga_total
    def hitung_harga_total(self, jumlah):
        """
        Menghitung total harga laptop dengan pajak 10%.
        
        Args:
            jumlah: Jumlah laptop yang dibeli
        
        Returns:
            float: Total harga termasuk pajak
        """
        harga_dasar = self.get_harga_dasar()
        pajak = harga_dasar * self.pajak_persen / 100
        harga_per_unit = harga_dasar + pajak
        return harga_per_unit * jumlah


# Class Smartphone mewarisi BarangElektronik
class Smartphone(BarangElektronik):
    """Class untuk produk Smartphone dengan pajak 5%"""
    
    def __init__(self, nama, harga_dasar, stok_awal, kamera):
        """
        Constructor Smartphone.
        
        Args:
            nama: Nama smartphone
            harga_dasar: Harga dasar smartphone
            stok_awal: Stok awal
            kamera: Spesifikasi kamera (contoh: "64MP")
        """
        # Memanggil constructor parent class
        super().__init__(nama, harga_dasar, stok_awal)
        self.kamera = kamera
        self.pajak_persen = 5  # Pajak khusus smartphone: 5%
    
    # POLYMORPHISM: Override method tampilkan_detail
    def tampilkan_detail(self):
        """Menampilkan detail smartphone"""
        harga_dasar = self.get_harga_dasar()
        pajak = harga_dasar * self.pajak_persen / 100
        return (f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}\n"
                f" Harga Dasar: Rp {harga_dasar:,} | Pajak({self.pajak_persen}%): Rp {pajak:,.0f}")
    
    # POLYMORPHISM: Override method hitung_harga_total
    def hitung_harga_total(self, jumlah):
        """
        Menghitung total harga smartphone dengan pajak 5%.
        
        Args:
            jumlah: Jumlah smartphone yang dibeli
        
        Returns:
            float: Total harga termasuk pajak
        """
        harga_dasar = self.get_harga_dasar()
        pajak = harga_dasar * self.pajak_persen / 100
        harga_per_unit = harga_dasar + pajak
        return harga_per_unit * jumlah


# ========== POLYMORPHISM - FUNGSI UNIVERSAL ==========
def proses_transaksi(daftar_barang):
    """
    Fungsi untuk memproses transaksi dari berbagai jenis barang.
    Mendemonstrasikan Polymorphism - satu fungsi untuk berbagai objek.
    
    Args:
        daftar_barang: List berisi tuple (objek_barang, jumlah_beli)
    """
    print("\n--- STRUK TRANSAKSI ---")
    total_tagihan = 0
    nomor = 1
    
    # Loop melalui semua barang (bisa Laptop atau Smartphone)
    for barang, jumlah in daftar_barang:
        # Cek stok terlebih dahulu
        if not barang.kurangi_stok(jumlah):
            continue  # Skip jika stok tidak cukup
        
        # Tampilkan detail (method ini berbeda untuk Laptop vs Smartphone)
        print(f"{nomor}. {barang.tampilkan_detail()}")
        
        # Hitung subtotal (perhitungan berbeda untuk Laptop vs Smartphone)
        subtotal = barang.hitung_harga_total(jumlah)
        print(f" Beli: {jumlah} unit | Subtotal: Rp {subtotal:,.0f}")
        print()
        
        total_tagihan += subtotal
        nomor += 1
    
    # Tampilkan total
    print("-" * 40)
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")
    print("-" * 40)


# ========== MAIN PROGRAM ==========
def main():
    """Fungsi utama untuk menjalankan program"""
    
    print("=" * 50)
    print("SISTEM MANAJEMEN INVENTARIS TECHMASTER")
    print("=" * 50)
    
    # ===== 1. SETUP DATA PRODUK =====
    print("\n--- SETUP DATA ---")
    
    # Buat produk Laptop
    laptop_rog = Laptop(
        nama="ROG Zephyrus",
        harga_dasar=20_000_000,
        stok_awal=0,
        processor="Ryzen 9"
    )
    
    # Buat produk Smartphone
    iphone = Smartphone(
        nama="iPhone 13",
        harga_dasar=15_000_000,
        stok_awal=0,
        kamera="12MP"
    )
    
    # ===== 2. ISI STOK =====
    # Tambah stok laptop
    laptop_rog.tambah_stok(10)
    
    # Coba tambah stok negatif (harus ditolak oleh validasi)
    iphone.tambah_stok(-5)
    
    # Tambah stok smartphone dengan nilai valid
    iphone.tambah_stok(20)
    
    # ===== 3. PROSES TRANSAKSI =====
    # User membeli: 2 Laptop dan 1 Smartphone
    keranjang_belanja = [
        (laptop_rog, 2),    # 2 unit ROG Zephyrus
        (iphone, 1)         # 1 unit iPhone 13
    ]
    
    # Proses transaksi menggunakan fungsi universal (Polymorphism)
    proses_transaksi(keranjang_belanja)
    
    # ===== 4. CEK STOK AKHIR =====
    print("\n--- STOK TERSISA ---")
    print(f"{laptop_rog.nama}: {laptop_rog.get_stok()} unit")
    print(f"{iphone.nama}: {iphone.get_stok()} unit")
    
    # ===== 5. DEMONSTRASI ENCAPSULATION =====
    print("\n--- TES KEAMANAN DATA (ENCAPSULATION) ---")
    print("Mencoba akses langsung ke __stok (TIDAK DIREKOMENDASIKAN):")
    try:
        # Ini akan gagal karena __stok adalah private
        print(f"laptop_rog.__stok = {laptop_rog.__stok}")
    except AttributeError as e:
        print(f"❌ Error: {e}")
        print("✓ Data terlindungi! Gunakan getter method: get_stok()")
        print(f"✓ Stok ROG (via getter): {laptop_rog.get_stok()} unit")


# ========== DEMONSTRASI ABSTRACTION ==========
def demo_abstraction():
    """Fungsi untuk mendemonstrasikan Abstract Class tidak bisa diinstansiasi"""
    print("\n--- TES ABSTRACT CLASS ---")
    print("Mencoba membuat objek langsung dari BarangElektronik...")
    try:
        # Ini akan error karena BarangElektronik adalah abstract class
        barang = BarangElektronik("Produk Test", 1000000, 10)
        print("Berhasil dibuat (seharusnya tidak mungkin!)")
    except TypeError as e:
        print(f"❌ Error: {e}")
        print("✓ Abstract class tidak bisa diinstansiasi langsung!")
        print("✓ Harus menggunakan child class (Laptop/Smartphone)")


# ========== JALANKAN PROGRAM ==========
if __name__ == "__main__":
    main()
    
    # Bonus: Demonstrasi Abstract Class
    demo_abstraction()
    
    print("\n" + "=" * 50)
    print("PROGRAM SELESAI - TERIMA KASIH!")
    print("=" * 50)