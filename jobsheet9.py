# Mengimpor library pandas untuk mengolah dan menggabungkan data tabel
import pandas as pd

# 1. Membaca data transaksi dan data toko (ganti nama file jika memakai transaksi_bersih_2.csv)
df_trx = pd.read_csv("transaksi_bersih.csv")
df_toko = pd.read_csv("toko.csv")

# 2. Jika kolom 'total' belum ada, hitung pendapatan setelah diskon
if "total" not in df_trx.columns:
    df_trx["total"] = (
        df_trx["qty"] * df_trx["harga_satuan"] * (1 - df_trx["diskon_pct"] / 100)
    )

# 3. Menggabungkan data transaksi dengan data toko berdasarkan kolom 'id_toko'
df_gabung = df_trx.merge(df_toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")

# 4. Membuat tabel ringkasan pendapatan per kota dan per metode bayar
ringkasan = df_gabung.pivot_table(
    index="kota",
    columns="metode_bayar",
    values="total",
    aggfunc="sum",
    fill_value=0,
)

# Menambahkan kolom total pendapatan per kota dan mengurutkan dari terbesar
ringkasan["Total_Pendapatan"] = ringkasan.sum(axis=1)
ringkasan = ringkasan.sort_values("Total_Pendapatan", ascending=False)

# Menghitung persentase (%) tiap metode bayar di masing-masing kota
kolom_metode = [col for col in ringkasan.columns if col != "Total_Pendapatan"]
persen_metode = ringkasan[kolom_metode].div(ringkasan["Total_Pendapatan"], axis=0) * 100

print("=== RINGKASAN PENDAPATAN PER KOTA & METODE BAYAR (Rp) ===")
print(ringkasan.round(0).astype(int))

print("\n=== PERSENTASE METODE BAYAR PER KOTA (%) ===")
print(persen_metode.round(2))

# 5. Menentukan dan mencetak rekomendasi prioritas per kota secara otomatis
print("\n=== REKOMENDASI PRIORITAS PER KOTA ===")
for kota, baris in ringkasan.iterrows():
    # Mengambil metode bayar dengan pendapatan tertinggi di kota tersebut
    prioritas_utama = baris[kolom_metode].idxmax()
    nilai_utama = baris[prioritas_utama]
    pct_utama = persen_metode.loc[kota, prioritas_utama]
    print(
        f"- {kota}: Prioritaskan {prioritas_utama} "
        f"(Rp{nilai_utama:,.0f} / {pct_utama:.1f}% dari total Rp{baris['Total_Pendapatan']:,.0f})"
    )