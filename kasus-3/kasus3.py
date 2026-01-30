import pandas as pd
import matplotlib.pyplot as plt
from collections import defaultdict
from itertools import combinations

# ============================================================
# SISTEM REKOMENDASI PRODUK SEDERHANA
# ============================================================
print("=" * 60)
print("SISTEM REKOMENDASI PRODUK E-COMMERCE")
print("=" * 60)
print()

# Baca Data CSV
data = pd.read_csv("riwayat.csv")
print("=== Data Riwayat Transaksi ===")
print(data)
print()

# Data Cleaning
print("=== Cek Data Kosong ===")
print(data.isnull().sum())
print()
data = data.dropna()

# Statistik Dasar
print("=== Statistik Transaksi ===")
print(f"Total Transaksi: {len(data)}")
print(f"Total Pelanggan: {data['pelanggan_id'].nunique()}")
print(f"Total Produk Unik: {data['produk'].nunique()}")
print()

# Hitung Frekuensi Produk (Produk Sering Dibeli)
frekuensi_produk = data.groupby('produk').agg({
    'jumlah': 'sum',
    'transaksi_id': 'count'
}).rename(columns={'transaksi_id': 'total_transaksi'})
frekuensi_produk = frekuensi_produk.sort_values('total_transaksi', ascending=False)

print("=== Produk Paling Sering Dibeli ===")
print(frekuensi_produk)
print()

# Produk Terlaris
produk_terlaris = frekuensi_produk.index[0]
print(f"Produk Terlaris: {produk_terlaris} ({frekuensi_produk.iloc[0]['total_transaksi']} transaksi)")
print()

# Analisis Pembelian per Pelanggan
pembelian_pelanggan = data.groupby('pelanggan_id')['produk'].apply(list).to_dict()
print("=== Riwayat Pembelian per Pelanggan ===")
for pelanggan, produk_list in pembelian_pelanggan.items():
    nama = data[data['pelanggan_id'] == pelanggan]['nama_pelanggan'].iloc[0]
    print(f"{pelanggan} ({nama}): {', '.join(produk_list)}")
print()

# Sistem Rekomendasi: Produk yang Sering Dibeli Bersamaan
# Menggunakan Association Rule sederhana
pasangan_produk = defaultdict(int)

# Hitung frekuensi pasangan produk yang dibeli bersamaan
for pelanggan, produk_list in pembelian_pelanggan.items():
    if len(produk_list) > 1:
        # Buat kombinasi pasangan dari produk yang dibeli pelanggan
        for pair in combinations(sorted(set(produk_list)), 2):
            pasangan_produk[pair] += 1

# Urutkan berdasarkan frekuensi
pasangan_terurut = sorted(pasangan_produk.items(), key=lambda x: x[1], reverse=True)

print("=== Produk yang Sering Dibeli Bersamaan ===")
for pair, freq in pasangan_terurut[:10]:
    print(f"{pair[0]} + {pair[1]}: {freq} pelanggan")
print()

# Fungsi Rekomendasi Produk
def rekomendasi_produk(produk_dibeli, pasangan_produk, top_n=3):
    """
    Memberikan rekomendasi berdasarkan produk yang sering dibeli bersamaan
    """
    rekomendasi = defaultdict(int)
    
    for pair, freq in pasangan_produk.items():
        if produk_dibeli in pair:
            # Ambil produk pasangannya
            produk_lain = pair[0] if pair[1] == produk_dibeli else pair[1]
            rekomendasi[produk_lain] += freq
    
    # Urutkan dan ambil top N
    rekomendasi_terurut = sorted(rekomendasi.items(), key=lambda x: x[1], reverse=True)
    return rekomendasi_terurut[:top_n]

# Demo Sistem Rekomendasi
print("=" * 60)
print("DEMO SISTEM REKOMENDASI")
print("=" * 60)
print()

produk_test = ["Laptop", "Smartphone", "Mouse", "Buku Python"]
for produk in produk_test:
    hasil = rekomendasi_produk(produk, pasangan_produk)
    print(f"Jika membeli '{produk}', rekomendasi:")
    if hasil:
        for i, (prod, score) in enumerate(hasil, 1):
            print(f"   {i}. {prod} (skor: {score})")
    else:
        print("   Tidak ada rekomendasi")
    print()

# Rekomendasi untuk Pelanggan Baru (Berdasarkan Popularitas)
print("=== Rekomendasi untuk Pelanggan Baru ===")
print("(Berdasarkan produk paling populer)")
top_5_produk = frekuensi_produk.head(5)
for i, (produk, row) in enumerate(top_5_produk.iterrows(), 1):
    print(f"{i}. {produk} - {row['total_transaksi']} transaksi")
print()

# Visualisasi
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Grafik 1: Produk Paling Sering Dibeli
ax1 = axes[0]
colors = plt.cm.Blues([0.3 + i*0.1 for i in range(len(frekuensi_produk))])
bars = ax1.barh(frekuensi_produk.index[::-1], frekuensi_produk['total_transaksi'][::-1], color=colors[::-1])
ax1.set_xlabel('Jumlah Transaksi')
ax1.set_title('Produk Paling Sering Dibeli', fontsize=14, fontweight='bold')

# Tambahkan label
for bar in bars:
    width = bar.get_width()
    ax1.text(width + 0.1, bar.get_y() + bar.get_height()/2, f'{int(width)}', 
             va='center', fontweight='bold')

# Grafik 2: Penjualan per Kategori
ax2 = axes[1]
kategori_data = data.groupby('kategori')['transaksi_id'].count()
colors2 = ['#FF6B6B', '#4ECDC4', '#45B7D1']
wedges, texts, autotexts = ax2.pie(kategori_data, labels=kategori_data.index, 
                                    autopct='%1.1f%%', colors=colors2, startangle=90)
ax2.set_title('Distribusi Transaksi per Kategori', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.show()
