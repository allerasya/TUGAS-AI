import pandas as pd
import numpy as np

# Membuat DataFrame
df = pd.DataFrame({
    'Cabang': ['Jakarta', 'Jakarta', 'Jakarta', 'Surabaya',
               'Surabaya', 'Bandung', ''],
    'Kategori': ['Elektronik', 'Elektronik', 'Fashion',
                 'Elektronik', 'Fashion', 'Fashion', 'Fashion'],
    'Penjualan': [1200, 800, 300, 1500, 400, 700, 1000]
})

# Menampilkan data awal
print(df)
print('======================')

# Data cleansing
df = df.replace(r'^\s*$', np.nan, regex=True)
df['Cabang'] = df['Cabang'].fillna('unknown').astype('string')

# 1. Ringkasan berdasarkan cabang (Named Aggregation)
ringkasan = df.groupby('Cabang').agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean'),
    transaksi_unik=('Kategori', 'nunique')
).reset_index()

print('Ringkasan berdasarkan cabang:')
print(ringkasan)

# 2. Pengelompokan berdasarkan cabang dan kategori
ringkasan_kategori = df.groupby(['Cabang', 'Kategori']).agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean'),
    jumlah_transaksi=('Penjualan', 'count')
).reset_index()

print('Ringkasan berdasarkan cabang dan kategori:')
print(ringkasan_kategori)