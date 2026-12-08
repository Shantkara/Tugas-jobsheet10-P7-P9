# Mengimpor library pandas untuk membaca, memeriksa, dan membersihkan data CSV
import pandas as pd

# Membaca file "pelanggan.csv" ke dalam DataFrame bernama df
df = pd.read_csv("pelanggan.csv")

# Menampilkan jumlah baris dan kolom pada dataset
print("Jumlah baris & kolom:", df.shape)

# Menghitung jumlah nilai kosong (NaN) pada setiap kolom
print("\n=== JUMLAH NILAI KOSONG PER KOLOM ===")
print(df.isnull().sum())

# Menghitung jumlah baris duplikat penuh (semua kolom sama)
jumlah_duplikat = df.duplicated().sum()
print("\nJumlah baris duplikat penuh:", jumlah_duplikat)

# Menampilkan baris yang terduplikasi (keep=False agar kedua salinannya terlihat)
print("\n=== CONTOH BARIS DUPLIKAT ===")
print(df[df.duplicated(keep=False)].sort_values("id_pelanggan"))

# Menampilkan seluruh nilai unik pada kolom 'kota' beserta jumlah kemunculannya
print("\n=== VARIASI PENULISAN KOTA (SEBELUM DIBERSIHKAN) ===")
print(df["kota"].value_counts(dropna=False))

# Membuat salinan DataFrame agar data asli (df) tetap aman
df_bersih = df.copy()

# Menghapus baris duplikat penuh dan mempertahankan kemunculan pertama
df_bersih = df_bersih.drop_duplicates(keep="first")

# Membersihkan spasi di awal/akhir teks pada kolom 'kota' dan merapikan huruf awal tiap kata
df_bersih["kota"] = df_bersih["kota"].astype(str).str.strip()
# Mengembalikan string "nan" akibat astype(str) menjadi nilai kosong (NaN) asli
df_bersih.loc[df_bersih["kota"].str.lower() == "nan", "kota"] = pd.NA

# Menyeragamkan kapitalisasi (contoh: "PADANG" -> "Padang", "bukittinggi" -> "Bukittinggi")
df_bersih["kota"] = df_bersih["kota"].str.title()

# Memetakan variasi penulisan/singkatan khusus menjadi penulisan baku
pemetaan_kota = {
    "Pdg": "Padang",
    "Bukit Tinggi": "Bukittinggi",
}
df_bersih["kota"] = df_bersih["kota"].replace(pemetaan_kota)

# Mengisi nilai kosong pada kolom 'kota' dan 'jenis_member' dengan label yang jelas
df_bersih["kota"] = df_bersih["kota"].fillna("Tidak Diketahui")
df_bersih["jenis_member"] = df_bersih["jenis_member"].fillna("Tidak Diketahui")

# Menampilkan hasil variasi 'kota' setelah dibersihkan
print("\n=== VARIASI PENULISAN KOTA (SETELAH DIBERSIHKAN) ===")
print(df_bersih["kota"].value_counts())

# Menyimpan hasil data yang sudah dibersihkan ke file CSV baru
df_bersih.to_csv("pelanggan_bersih.csv", index=False)
print("\nFile 'pelanggan_bersih.csv' berhasil disimpan.")