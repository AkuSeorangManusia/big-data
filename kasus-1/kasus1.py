import pandas as pd
import matplotlib.pyplot as plt

# Baca Data CSV
data = pd.read_csv("penjualan.csv", header=None, names=["tanggal", "produk", "jumlah", "harga"])
print("=== Data Penjualan ===")
print(data)
print()

# Data Cleaning
# Cek data kosong
print("=== Cek Data Kosong ===")
print(data.isnull().sum())
print()

# Hapus data kosong jika ada
data = data.dropna()

# Hitung Total Penjualan
# Tambahkan kolom total_penjualan
data["total_penjualan"] = data["jumlah"] * data["harga"]
print("=== Data dengan Total Penjualan ===")
print(data)
print()

# Hitung Total Penjualan per Produk
total_produk = data.groupby("produk")["total_penjualan"].sum()
print("=== Total Penjualan per Produk ===")
print(total_produk)
print()

# Tentukan Produk Terlaris
produk_terlaris = total_produk.idxmax()
print("Produk terlaris adalah:", produk_terlaris)
print()

# Grafik Produk Terlaris
total_produk.plot(kind="bar")
plt.title("Total Penjualan per Produk")
plt.xlabel("Produk")
plt.ylabel("Total Penjualan (Rp)")
plt.tight_layout()
plt.show()
