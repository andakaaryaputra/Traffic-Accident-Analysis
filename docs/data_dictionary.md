# Data Dictionary & Audit Risiko Kolom — US Accidents (Sampel 500.000 Baris)

- **Sumber Dataset**: US Accidents (Sobhan Moosavi, Kaggle), file `US_Accidents_March23.csv`
- **Ukuran Dataset Penuh**: 7.728.394 baris × 46 kolom
- **Ukuran Sampel**: 500.000 baris × 46 kolom (`random_state=42`, uniform random sampling)
- **Duplikat pada Sampel**: 0 baris duplikat persis, 0 ID duplikat

## 1. Perbandingan Distribusi `Severity` (Dataset Penuh vs Sampel)

| Severity | Full Count | Full (%) | Sample Count | Sample (%) | Selisih (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 67.366 | 0,8717% | 4.440 | 0,8880% | +0,0163 |
| 2 | 6.156.981 | 79,6670% | 398.140 | 79,6280% | -0,0390 |
| 3 | 1.299.337 | 16,8125% | 84.001 | 16,8002% | -0,0123 |
| 4 | 204.710 | 2,6488% | 13.419 | 2,6838% | +0,0350 |

Selisih proporsi per kelas berada di bawah 0,04 poin persentase, sehingga sampel acak 500.000 baris representatif terhadap distribusi target dataset penuh.

## 2. Data Dictionary (46 Kolom)

| # | Kolom | Tipe | Arti | Missing (%) | Catatan Kualitas & Risiko |
| ---: | --- | --- | --- | ---: | --- |
| 1 | `ID` | `str` | Identifier unik catatan kecelakaan | 0,00% | Unik 100% (`500.000`). **Non-Informative** (tidak dipakai sebagai fitur). |
| 2 | `Source` | `str` | Sumber API pelaporan (`Source1`, `Source2`, `Source3`) | 0,00% | 3 nilai unik; `Source1` = 55,99%. **Bias Pelaporan** (jangan dijadikan fitur kausal). |
| 3 | `Severity` | `int64` | Tingkat keparahan dampak lalu lintas (1 = teringan, 4 = terberat) | 0,00% | **Target**. Sangat tidak seimbang (`Severity 2` = 79,63%, `Severity 1` = 0,89%). |
| 4 | `Start_Time` | `str` | Waktu mulai kejadian kecelakaan (waktu lokal) | 0,00% | Masih bertipe string; perlu konversi ke `datetime` pada Minggu 2. |
| 5 | `End_Time` | `str` | Waktu berakhirnya dampak lalu lintas | 0,00% | **Leakage / Post-Event**: hanya diketahui setelah kejadian selesai. |
| 6 | `Start_Lat` | `float64` | Garis lintang titik awal kejadian | 0,00% | Rentang 24,57–49,00 (wilayah AS daratan). |
| 7 | `Start_Lng` | `float64` | Garis bujur titik awal kejadian | 0,00% | Rentang -124,55 s.d. -67,70. |
| 8 | `End_Lat` | `float64` | Garis lintang titik akhir kemacetan | 44,01% | **Leakage / Post-Event** & missing tinggi (220.074 baris). |
| 9 | `End_Lng` | `float64` | Garis bujur titik akhir kemacetan | 44,01% | **Leakage / Post-Event** & missing tinggi (220.074 baris). |
| 10 | `Distance(mi)` | `float64` | Panjang ruas jalan terdampak (mil) | 0,00% | **Leakage / Post-Event**: dipengaruhi oleh keparahan kejadian (maks 115,38 mi). |
| 11 | `Description` | `str` | Deskripsi teks bebas tentang kejadian | 0,00% | **Leakage / Post-Event**: teks sering menyebut penutupan jalur atau dampak. |
| 12 | `Street` | `str` | Nama jalan lokasi kejadian | 0,15% | Kardinalitas sangat tinggi (88.387 nilai unik). |
| 13 | `City` | `str` | Nama kota | 0,00% (14 baris) | Kardinalitas tinggi (9.488 nilai unik); top: Miami (2,39%). |
| 14 | `County` | `str` | Nama county/kabupaten | 0,00% | 1.606 nilai unik; top: Los Angeles (6,78%). |
| 15 | `State` | `str` | Kode negara bagian AS (2 huruf) | 0,00% | 49 nilai unik; top: CA (22,46%). Perlu waspada bias cakupan pelaporan antar state. |
| 16 | `Zipcode` | `str` | Kode pos | 0,02% | 128.525 nilai unik. |
| 17 | `Country` | `str` | Negara | 0,00% | **Non-Informative**: konstan `US` (1 nilai unik). |
| 18 | `Timezone` | `str` | Zona waktu (`US/Eastern`, dll.) | 0,10% | 4 nilai unik; terbanyak `US/Eastern` (46,24%). |
| 19 | `Airport_Code` | `str` | Kode stasiun cuaca bandara terdekat | 0,30% | 1.883 nilai unik. |
| 20 | `Weather_Timestamp` | `str` | Waktu pencatatan cuaca | 1,55% | **Auxiliary Timestamp**; bertipe string. |
| 21 | `Temperature(F)` | `float64` | Suhu udara (°F) | 2,13% | Rentang -35,0 s.d. 207,0°F (nilai ekstrem 207°F perlu dicek sebagai outlier/error). |
| 22 | `Wind_Chill(F)` | `float64` | Suhu terasa angin (°F) | 25,81% | Missing cukup tinggi (129.068 baris); maks 207,0°F. |
| 23 | `Humidity(%)` | `float64` | Kelembapan relatif (%) | 2,26% | Rentang valid 1,0–100,0%. |
| 24 | `Pressure(in)` | `float64` | Tekanan udara (inci Hg) | 1,83% | Terdapat nilai mustahil: min 0,00 in dan maks 58,63 in (perlu cleaning Minggu 2). |
| 25 | `Visibility(mi)` | `float64` | Jarak pandang (mil) | 2,29% | Median 10,0 mi; maks 140,0 mi (outlier ekstrem). |
| 26 | `Wind_Direction` | `str` | Arah angin | 2,28% | 24 nilai unik (terdapat variasi penulisan seperti `CALM` vs `Calm`). |
| 27 | `Wind_Speed(mph)` | `float64` | Kecepatan angin (mph) | 7,44% | Terdapat nilai mustahil: maks 1.087,0 mph (sensor error). |
| 28 | `Precipitation(in)` | `float64` | Curah hujan (inci) | 28,51% | Missing tinggi (142.539 baris); median 0,00 in, maks 24,00 in. |
| 29 | `Weather_Condition` | `str` | Deskripsi kondisi cuaca (`Fair`, `Light Rain`, dll.) | 2,25% | 108 nilai unik; perlu penyederhanaan kategori pada Minggu 2. |
| 30 | `Amenity` | `bool` | Ada fasilitas umum di sekitar titik kejadian | 0,00% | 98,75% `False`. |
| 31 | `Bump` | `bool` | Ada polisi tidur/speed bump | 0,00% | 99,95% `False`. |
| 32 | `Crossing` | `bool` | Dekat penyeberangan | 0,00% | 88,69% `False`. |
| 33 | `Give_Way` | `bool` | Dekat rambu beri jalan | 0,00% | 99,51% `False`. |
| 34 | `Junction` | `bool` | Dekat persimpangan/simpang susun | 0,00% | 92,59% `False`. |
| 35 | `No_Exit` | `bool` | Jalan buntu | 0,00% | 99,75% `False`. |
| 36 | `Railway` | `bool` | Dekat perlintasan kereta | 0,00% | 99,12% `False`. |
| 37 | `Roundabout` | `bool` | Dekat bundaran | 0,00% | 99,9976% `False` (hanya 12 `True`). |
| 38 | `Station` | `bool` | Dekat stasiun/halte | 0,00% | 97,37% `False`. |
| 39 | `Stop` | `bool` | Dekat rambu berhenti (Stop) | 0,00% | 97,22% `False`. |
| 40 | `Traffic_Calming` | `bool` | Ada fitur penenang lalu lintas | 0,00% | 99,90% `False`. |
| 41 | `Traffic_Signal` | `bool` | Dekat lampu lalu lintas | 0,00% | 85,19% `False`. |
| 42 | `Turning_Loop` | `bool` | Ada putaran balik khusus | 0,00% | **Non-Informative**: konstan `False` (100,00% pada sampel). |
| 43 | `Sunrise_Sunset` | `str` | Siang/Malam berdasarkan matahari terbit/terbenam | 0,29% | 2 nilai unik (`Day` 69,03%). |
| 44 | `Civil_Twilight` | `str` | Siang/Malam berdasarkan civil twilight | 0,29% | 2 nilai unik (`Day` 73,67%). |
| 45 | `Nautical_Twilight` | `str` | Siang/Malam berdasarkan nautical twilight | 0,29% | 2 nilai unik (`Day` 78,55%). |
| 46 | `Astronomical_Twilight` | `str` | Siang/Malam berdasarkan astronomical twilight | 0,29% | 2 nilai unik (`Day` 82,46%). |
