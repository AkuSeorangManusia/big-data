import pandas as pd
import matplotlib.pyplot as plt
import re
from collections import Counter

# Baca Data CSV
print("=" * 50)
print("ANALISIS TREN MEDIA SOSIAL")
print("=" * 50)
print()

data = pd.read_csv("trending.csv")
print("=== Data Komentar Media Sosial ===")
print(data)
print()

# Data Cleaning
print("=== Cek Data Kosong ===")
print(data.isnull().sum())
print()

data = data.dropna()

# Ekstrak Hashtag dari Komentar
def ekstrak_hashtag(text):
    """Mengambil semua hashtag dari teks"""
    hashtags = re.findall(r'#(\w+)', text.lower())
    return hashtags

# Gabungkan semua komentar dan ekstrak hashtag
semua_hashtag = []
for komentar in data['komentar']:
    hashtags = ekstrak_hashtag(komentar)
    semua_hashtag.extend(hashtags)

print("=== Semua Hashtag yang Ditemukan ===")
print(semua_hashtag)
print()

# Hitung Frekuensi Hashtag
frekuensi_hashtag = Counter(semua_hashtag)
print("=== Frekuensi Hashtag ===")
for hashtag, jumlah in frekuensi_hashtag.most_common():
    print(f"#{hashtag}: {jumlah} kali")
print()

# Konversi ke DataFrame untuk Analisis
df_hashtag = pd.DataFrame(frekuensi_hashtag.most_common(), columns=['hashtag', 'frekuensi'])
print("=== DataFrame Frekuensi Hashtag ===")
print(df_hashtag)
print()

# Tentukan Hashtag Terpopuler
hashtag_terpopuler = df_hashtag.iloc[0]['hashtag']
frekuensi_tertinggi = df_hashtag.iloc[0]['frekuensi']
print(f"Hashtag terpopuler adalah: #{hashtag_terpopuler} ({frekuensi_tertinggi} kali)")
print()

# Top 5 Hashtag
top_5 = df_hashtag.head(5)
print("=== Top 5 Hashtag Trending ===")
for i, row in top_5.iterrows():
    print(f"{i+1}. #{row['hashtag']} - {row['frekuensi']} kali")
print()

# Visualisasi Tren Hashtag (Bar Chart)
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
colors = plt.cm.viridis([i/len(top_5) for i in range(len(top_5))])
bars = plt.bar(top_5['hashtag'], top_5['frekuensi'], color=colors)
plt.title("Top 5 Hashtag Trending", fontsize=14, fontweight='bold')
plt.xlabel("Hashtag")
plt.ylabel("Frekuensi")
plt.xticks(rotation=45, ha='right')

# Tambahkan label nilai di atas bar
for bar, freq in zip(bars, top_5['frekuensi']):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
             str(freq), ha='center', va='bottom', fontweight='bold')

# Visualisasi Pie Chart
plt.subplot(1, 2, 2)
plt.pie(top_5['frekuensi'], labels=top_5['hashtag'], autopct='%1.1f%%', 
        colors=colors, startangle=90)
plt.title("Distribusi Top 5 Hashtag", fontsize=14, fontweight='bold')

plt.tight_layout()
plt.show()
