# Ringkasan Temuan EDA & Tren Waktu (Minggu 3)

Seluruh temuan berikut disusun menggunakan **bahasa asosiasi** berdasarkan sampel bersih 500.000 baris (`us_accidents_clean.csv`).

1. **Ketidakseimbangan Kelas `Severity`**: `Severity 2` mendominasi (**79,63%**), diikuti `Severity 3` (**16,80%**), `Severity 4` (**2,68%**), dan `Severity 1` (**0,89%**). Hal ini menegaskan bahwa evaluasi model di Minggu 5 wajib memakai `F1-macro`, recall per kelas, dan confusion matrix (bukan accuracy saja).
2. **Pola Bimodal Jam Sibuk**: Jumlah kejadian tercatat memuncak pada pagi hari pukul **07:00** (7,63%) dan **08:00** (7,47%), serta sore hari pukul **16:00** (7,59%) dan **17:00** (7,46%), yang berasosiasi dengan jam berangkat dan pulang kerja.
3. **Dominasi Hari Kerja**: Hari kerja (Senin–Jumat) menyumbang sekitar **84,0%** dari total kejadian (tertinggi Jumat **17,75%**), sedangkan akhir pekan jauh lebih rendah (Sabtu **8,70%**, Minggu **7,28%**).
4. **Pola Musiman Bulanan**: Frekuensi kejadian tercatat lebih tinggi pada akhir musim gugur hingga musim dingin (**Desember 10,94%**, **November 9,87%**, **Januari 9,70%**) dibandingkan musim panas (**Juli 6,65%**).
5. **Artefak Cakupan Sumber pada Tren Tahunan**: Kenaikan jumlah catatan dari 2016 (`26.397`) hingga 2022 (`114.384`) berasosiasi erat dengan ekspansi pelaporan `Source1` (dari `8.264` di 2016 menjadi `98.965` di 2022), sementara `Source2` dan `Source3` bernilai `0` pada 2023 (data parsial). Oleh karena itu, tren naik tahunan **tidak dapat diartikan** sebagai kenaikan jumlah kecelakaan nyata di lapangan.
6. **Perbedaan Proporsi `Severity` Siang vs Malam**: Proporsi `Severity 4` tercatat lebih tinggi pada **Malam** (**3,56%**) dibandingkan **Siang** (**2,27%**), sedangkan `Severity 3` sedikit lebih tinggi pada **Siang** (**17,47%** vs **15,41%**).
7. **Korelasi Monotonik Fitur Numerik Lemah**: Korelasi Spearman antara `Severity` dan masing-masing fitur numerik cuaca secara terpisah tergolong sangat lemah (`|r| < 0,09`), mengindikasikan bahwa keparahan berasosiasi dengan kombinasi fitur (lokasi, waktu, jalan, cuaca), bukan satu variabel numerik tunggal.
