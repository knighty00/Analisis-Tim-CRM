import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- Langkah 1: Membuat Data Simulasi (Ganti ini dengan data asli Anda) ---
# Di proyek nyata, Anda akan memuat data Google Sheets dari Kasus 1 di sini.
# Kita buat 500 pelanggan simulasi.
np.random.seed(42)
jumlah_pelanggan = 500
data = {
    'Unique_Customer': [f'C{i}' for i in range(jumlah_pelanggan)],
    # Profit: Distribusi miring (kebanyakan profit kecil, sedikit profit besar)
    'Total_Profit': np.random.gamma(2.0, 150.0, jumlah_pelanggan),
    # Frekuensi: Kebanyakan beli 1-2 kali, sedikit yang beli > 10 kali
    'Frequency': np.random.poisson(3, jumlah_pelanggan) + 1 
}
df_pelanggan = pd.DataFrame(data)

# --- Langkah 2: Menerapkan Segmentasi (Logika Inti) ---
# Kita bagi pelanggan jadi 4 kuadran berdasarkan median
profit_median = df_pelanggan['Total_Profit'].median()
freq_median = df_pelanggan['Frequency'].median()

# Fungsi untuk menentukan segmen
def tentukan_segmen(row):
    if row['Total_Profit'] >= profit_median and row['Frequency'] >= freq_median:
        return '1. Champions (High Profit, High Freq)'
    if row['Total_Profit'] >= profit_median and row['Frequency'] < freq_median:
        return '2. Potential (High Profit, Low Freq)'
    if row['Total_Profit'] < profit_median and row['Frequency'] >= freq_median:
        return '3. Loyal (Low Profit, High Freq)'
    return '4. At Risk (Low Profit, Low Freq)'

df_pelanggan['Segment'] = df_pelanggan.apply(tentukan_segmen, axis=1)

# --- Langkah 3: Membuat Visualisasi Mock-up Halaman 1 ---
# (Teknik: Scatter plot dari Seaborn, terinspirasi Kasus 6)
plt.figure(figsize=(12, 8))
sns.scatterplot(
    data=df_pelanggan,
    x='Frequency',
    y='Total_Profit',
    hue='Segment',
    palette='viridis', # Anda bisa ganti palet warna
    s=100,             # Ukuran titik
    alpha=0.7
)
plt.title('Mock-up Halaman 1: Segmentasi Pelanggan (Profit vs Frekuensi)', fontsize=16)
plt.xlabel('Frekuensi Pembelian (Frequency)', fontsize=12)
plt.ylabel('Total Keuntungan (Total Profit)', fontsize=12)
plt.legend(title='Segmentasi Pelanggan')
plt.grid(True, linestyle='--', alpha=0.5)
plt.axhline(profit_median, color='grey', linestyle='--', linewidth=1)
plt.axvline(freq_median, color='grey', linestyle='--', linewidth=1)
plt.tight_layout()

# Menyimpan gambar mock-up Halaman 1
plt.savefig('mockup_page_1_segmentation.png')
print("Mock-up Halaman 1 (Segmentasi) telah disimpan sebagai 'mockup_page_1_segmentation.png'")


# --- Langkah 4: Membuat Visualisasi Mock-up Halaman 2 ---
# (Teknik: Bar chart dari Seaborn, terinspirasi Kasus 6)

# Kita buat data simulasi untuk "Top 5 Kategori" dari segmen 'Champions'
data_kategori = {
    'Kategori': ['School & Education', 'Mobile & Tablets', 'Fashion', 'Otomotif', 'Rumah Tangga'],
    'Total_Profit_Segment': [15000, 11000, 8500, 7000, 5000]
}
df_kategori_champions = pd.DataFrame(data_kategori)

plt.figure(figsize=(10, 7))
sns.barplot(
    data=df_kategori_champions,
    x='Total_Profit_Segment',
    y='Kategori',
    palette='viridis'
)
plt.title("Mock-up Halaman 2: Profil Segmen 'Champions'\n(Top 5 Kategori Produk)", fontsize=16)
plt.xlabel('Total Keuntungan dari Segmen ini', fontsize=12)
plt.ylabel('Kategori Produk', fontsize=12)
plt.tight_layout()

# Menyimpan gambar mock-up Halaman 2
plt.savefig('mockup_page_2_details.png')
print("Mock-up Halaman 2 (Detail Kategori) telah disimpan sebagai 'mockup_page_2_details.png'")