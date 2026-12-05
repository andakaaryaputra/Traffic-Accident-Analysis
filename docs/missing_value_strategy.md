# Strategi Penanganan Missing Value — US Accidents (Minggu 2)

Setiap keputusan penanganan *missing value* didasarkan pada pola *missingness* (berdasarkan `Source`, `Year`, dan stasiun cuaca) tanpa mengarang nilai.

## 1. Temuan Pola Missingness (Sampel 500.000 Baris)

| Kolom | Missing (%) | Pola Utama |
| --- | ---: | --- |
| `End_Lat`, `End_Lng` | 44,01% | **Sistematis (100% missing di `Source2` & `Source3`, 0% di `Source1`)**. |
| `Precipitation(in)` | 28,51% | **Berpola waktu**: 87–91% missing pada 2016–2018 vs 3,7–5,2% pada 2020–2023. |
| `Wind_Chill(F)` | 25,81% | **Berpola waktu**: 81–90% missing pada 2016–2018 vs 2,8–3,4% pada 2020–2023. |
| `Wind_Speed(mph)` | 7,44% | **Berpola waktu**: ~19% missing pada 2016–2018 vs ~2,5–3,1% pada 2020–2023. |
| `Visibility(mi)`, `Wind_Direction`, `Humidity(%)`, `Weather_Condition`, `Temperature(F)`, `Pressure(in)` | 1,83%–2,29% | Stabil lintas tahun & source (~1,5–2,6%), terkait ketiadaan laporan stasiun cuaca (`Weather_Timestamp` missing 1,55%). |
| `Airport_Code`, `Sunrise_Sunset`, `*_Twilight`, `Street`, `Timezone`, `Zipcode`, `City` | 0,00%–0,30% | Sangat kecil; sebagian besar akibat pencocokan geokode/stasiun terdekat. |

## 2. Keputusan Strategi per Kelompok Kolom

1. **`End_Lat`, `End_Lng`**:
   - **Keputusan**: Dibiarkan `NaN` pada dataset bersih EDA; **dibuang dari fitur pemodelan ML**.
   - **Alasan**: Selain 100% kosong pada `Source2`/`Source3`, kolom ini berisiko *data leakage* (pasca-kejadian).
   - **Risiko jika diimputasi**: Mengarang koordinat akhir kemacetan dan membocorkan informasi target.

2. **`Precipitation(in)`, `Wind_Chill(F)`, `Wind_Speed(mph)`**:
   - **Keputusan**: Dibiarkan `NaN` pada dataset bersih untuk EDA (jangan diisi `0` secara global karena pada 2016–2018 artinya *tidak tercatat*, bukan *tidak hujan*). Pada pipeline ML (Minggu 5), gunakan `SimpleImputer(strategy="median", add_indicator=True)` yang di-*fit* **hanya pada data train**.
   - **Alasan**: Distribusi sangat miring (*skewed*) dan pola *missing* membawa sinyal era pencatatan/source (`add_indicator=True` menangkap sinyal tersebut tanpa mengubah distribusi asli).

3. **Atribut Cuaca Stabil (`Temperature(F)`, `Humidity(%)`, `Pressure(in)`, `Visibility(mi)`, `Weather_Condition`, `Wind_Direction`)**:
   - **Keputusan**: Dibiarkan `NaN` pada dataset bersih untuk EDA; pada pipeline ML diimputasi **median** (numerik) dan **`"Unknown"` / modus** (kategorikal) dengan `fit` hanya pada data train.
   - **Alasan**: Proporsi missing kecil (<2,3%) dan relatif merata lintas waktu, sehingga imputasi sederhana di train tidak mendistorsi distribusi.

4. **Atribut Waktu/Lokasi Minor (`Sunrise_Sunset`, `Timezone`, `City`, `Street`, `Zipcode`, `Airport_Code`, `*_Twilight`)**:
   - **Keputusan**: Dibiarkan `NaN` di dataset bersih agar tidak memalsukan atribut lokasi/waktu; untuk kolom yang dipakai di ML (misalnya `Sunrise_Sunset`, `Timezone`), diimputasi `"Unknown"` atau modus pada pipeline train.
