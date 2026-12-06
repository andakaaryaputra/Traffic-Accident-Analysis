# Ringkasan Analisis Lokasi, Cuaca, dan Kondisi Jalan (Minggu 4)

Seluruh temuan berikut disusun menggunakan **bahasa asosiasi** berdasarkan sampel bersih 500.000 baris (`us_accidents_clean.csv`).

## 1. Distribusi Geografis & Bias Pelaporan
- **Top 5 State**: California (`CA`: 112.283 / **22,46%**), Florida (`FL`: 56.867 / **11,37%**), Texas (`TX`: 37.961 / **7,59%**), South Carolina (`SC`: 24.510 / **4,90%**), dan New York (`NY`: 22.769 / **4,55%**).
- **Top 5 City**: Miami (`11.948` / **2,39%**), Houston (`11.253` / **2,25%**), Los Angeles (`10.140` / **2,03%**), Charlotte (`8.845` / **1,77%**), dan Dallas (`8.529` / **1,71%**).
- **Catatan Bias Pelaporan**: Tingginya jumlah catatan pada state tertentu (misalnya `SC` di peringkat 4) berasosiasi dengan cakupan pelaporan API/sensor lalu lintas, panjang jaringan jalan tol, dan populasi — **bukan** bukti bahwa state tersebut memiliki tingkat bahaya per kapita tertinggi. Angka per kapita tidak dihitung karena tidak ada data populasi pembanding yang valid.

## 2. Cuaca & `Severity` (Uji Chi-Square & Kruskal-Wallis)
- **Kategori Cuaca (`weather_category`)**: Uji Chi-square menunjukkan asosiasi signifikan secara statistik (`χ² = 2.507,91`, `dof = 21`, `p < 0,001`, Cramér's V = `0,0409`). Proporsi `Severity 4` tercatat lebih tinggi pada kondisi `Snow_Ice` (**3,88%**) dibanding `Clear` (**2,58%**), sedangkan proporsi `Severity 3` lebih tinggi pada `Rain` (**20,06%**) dibanding `Clear` (**14,41%**).
- **Fitur Cuaca Numerik**: Uji Kruskal-Wallis across `Severity` 1–4 signifikan pada seluruh 5 fitur (`p < 1e-29`), misalnya median `Temperature(F)` menurun dari `73,0°F` (`Severity 1`) ke `61,0°F` (`Severity 4`) dan median `Humidity(%)` meningkat dari `67,0%` ke `70,0%`.
- **Batasan Kausalitas**: Temuan ini **tidak membuktikan cuaca sebagai penyebab kecelakaan**, karena dataset hanya mencatat kejadian kecelakaan tanpa data pembanding saat *tidak* terjadi kecelakaan (tidak ada eksposur volume lalu lintas per kondisi cuaca).

## 3. Kondisi Jalan & `Severity`
- **`Junction` (`True` = 7,41%)**: Berasosiasi dengan **peningkatan** proporsi `Severity` tinggi (3 & 4), yaitu **26,73%** saat `True` vs **18,90%** saat `False` (`+7,83 pp`, `χ² = 1.369,69`, Cramér's V = `0,0523`).
- **`Traffic_Signal` (`True` = 14,81%)**, **`Crossing` (`True` = 11,31%)**, dan **`Stop` (`True` = 2,78%)**: Berasosiasi dengan **penurunan** proporsi `Severity` tinggi:
  - `Traffic_Signal`: **9,63%** (`True`) vs **21,20%** (`False`), selisih `-11,57 pp` (Cramér's V = `0,1209`).
  - `Crossing`: **7,22%** (`True`) vs **21,05%** (`False`), selisih `-13,83 pp` (Cramér's V = `0,1195`).
  - `Stop`: **5,97%** (`True`) vs **19,87%** (`False`), selisih `-13,90 pp` (Cramér's V = `0,0615`).
- Secara pola data, kejadian di sekitar persimpangan bersinyal/penyeberangan berasosiasi dengan keparahan dampak yang lebih rendah (umumnya zona kecepatan rendah perkotaan), sedangkan `Junction` berasosiasi dengan keparahan lebih tinggi.
