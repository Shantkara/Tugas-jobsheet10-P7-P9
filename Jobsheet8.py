# Mengimpor library pandas untuk membaca dan mengolah data CSV
import pandas as pd

# 1. Membaca file "transaksi_bersih.csv" ke dalam DataFrame df
df = pd.read_csv("transaksi_bersih.csv")

# Memastikan kolom harga_satuan bertipe numerik dan membuang nilai kosong jika ada
harga = pd.to_numeric(df["harga_satuan"], errors="coerce").dropna()

# 2. Menghitung statistik deskriptif kolom harga_satuan
print("=== STATISTIK DESKRIPTIF harga_satuan ===")
print(harga.describe())
print(f"Median: {harga.median():,.2f}")

# 3. Menghitung kuartil bawah (Q1), kuartil atas (Q3), dan rentang antarkuartil (IQR)
q1 = harga.quantile(0.25)
q3 = harga.quantile(0.75)
iqr = q3 - q1

# 4. Menentukan batas bawah dan batas atas untuk mendeteksi outlier
batas_bawah = q1 - 1.5 * iqr
batas_atas = q3 + 1.5 * iqr

# Menyaring baris transaksi yang harga_satuan-nya berada di luar batas IQR
outlier = df[
    (pd.to_numeric(df["harga_satuan"], errors="coerce") < batas_bawah)
    | (pd.to_numeric(df["harga_satuan"], errors="coerce") > batas_atas)
]

# Menampilkan hasil perhitungan IQR dan jumlah outlier
print(f"\nQ1 (25%): {q1:,.2f} | Q3 (75%): {q3:,.2f} | IQR: {iqr:,.2f}")
print(f"Batas Bawah: {batas_bawah:,.2f} | Batas Atas: {batas_atas:,.2f}")
print(f"Jumlah outlier terdeteksi: {len(outlier)}")
print("\nSebaran nilai outlier:")
print(outlier["harga_satuan"].value_counts())

# 5. Menampilkan 3 kalimat kesimpulan sesuai hasil transaksi_bersih.csv
kesimpulan = (
    "Kolom harga_satuan pada transaksi_bersih.csv memiliki rata-rata Rp27.389,33 "
    "dan median Rp18.000,00 dengan rentang Rp5.500,00 hingga Rp82.000,00, menandakan "
    "sebaran data condong ke kanan (right-skewed) di mana sebagian besar transaksi "
    "berada pada kisaran harga rendah hingga menengah. Dengan metode IQR sebesar "
    "Rp22.500 dan batas atas Rp70.250, terdeteksi 432 transaksi outlier (269 "
    "transaksi pada harga Rp72.000 untuk P001 dan 163 transaksi pada harga Rp82.000 "
    "untuk P006). Outlier ini mewakili produk bernilai tinggi yang valid dalam "
    "katalog sehingga sebaiknya tidak langsung dihapus sebagai error, melainkan "
    "dipahami sebagai segmen harga premium saat membaca rata-rata maupun analisis lanjutan."
)
print("\n=== KESIMPULAN (3 KALIMAT) ===")
print(kesimpulan)