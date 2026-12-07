# Desain Eksperimen Machine Learning & Audit Leakage 

## 1. Formulasi Target: 4 Kelas vs Biner
- **Pilihan Utama: Klasifikasi 4 Kelas (`Severity` 1, 2, 3, 4)**.
  - *Pro*: Mempertahankan informasi granular tingkat dampak lalu lintas (terutama membedakan `Severity 3` dan `Severity 4`, serta `Severity 1` yang jarang).
  - *Kontra*: Ketidakseimbangan kelas ekstrem (`Severity 2` = 79,63%, `Severity 1` = 0,89%, `Severity 4` = 2,68%) membuat *recall* kelas minoritas lebih menantang.
  - *Alternatif Biner* (`{1,2}` ringan vs `{3,4}` berat): Lebih mudah dioptimalkan jika kebutuhan operasional hanya *triage* keparahan tinggi, namun kehilangan pembedaan antar-tingkat.

## 2. Strategi Pembagian Data (Split)
- **Utama**: *Stratified Train/Test Split* 80/20 (`random_state=42`) sebelum seluruh proses imputasi, *scaling*, dan *encoding*.
- **Uji Generalisasi Temporal**: Evaluasi tambahan dengan *Temporal Split* (`year <= 2021` sebagai train, `year >= 2022` sebagai test) untuk menguji ketahanan model terhadap pergeseran cakupan sumber data lintas waktu.

## 3. Daftar Fitur Final (Bebas Leakage)
Total **29 fitur** yang tersedia pada saat kejadian tercatat:
- **Numerik (12)**: `Start_Lat`, `Start_Lng`, `Temperature(F)`, `Wind_Chill(F)`, `Humidity(%)`, `Pressure(in)`, `Visibility(mi)`, `Wind_Speed(mph)`, `Precipitation(in)`, `hour`, `day_of_week`, `month`.
- **Kategorikal (5)**: `weather_category`, `Wind_Direction`, `Sunrise_Sunset`, `Timezone`, `State`.
- **Boolean (12)**: `is_weekend`, `is_rush_hour`, `Traffic_Signal`, `Crossing`, `Junction`, `Stop`, `Station`, `Amenity`, `Railway`, `Give_Way`, `No_Exit`, `Traffic_Calming`.

**Kolom yang Dikecualikan Secara Eksplisit**:
- *Leakage / Post-Event*: `End_Time`, `End_Lat`, `End_Lng`, `Distance(mi)`, `Description`.
- *Non-Informative / Bias / Artefak*: `ID`, `Source`, `Country`, `Turning_Loop`, `year` (berasosiasi dengan ekspansi `Source1`, bukan karakteristik kejadian).
- *Redundan / Kardinalitas Ekstrem / Near-Zero Variance*: `Start_Time`, `Weather_Timestamp`, `Weather_Condition` (digantikan `weather_category`), `Street`, `City`, `County`, `Zipcode`, `Airport_Code`, `Civil_Twilight`, `Nautical_Twilight`, `Astronomical_Twilight`, `Bump`, `Roundabout`.

## 4. Penanganan Ketidakseimbangan Kelas (Train-Only)
- Menggunakan pembobotan kelas (`class_weight="balanced"`) di dalam `Pipeline` pada data train (dan tiap fold *cross-validation*), tanpa melakukan *oversampling*/*undersampling* pada data test.
- Metrik wajib: **F1-macro**, **F1-weighted**, **precision/recall/F1 per kelas**, **normalized confusion matrix**, dan **ROC-AUC (OvR)** — bukan *accuracy* saja.
