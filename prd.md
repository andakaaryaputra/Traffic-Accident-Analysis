PRD: Proyek Analisis US Accidents bersama agent
Dataset: US Accidents (Sobhan Moosavi, Kaggle), https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents Ukuran data yang dipakai: 500.000 baris (sampel dari dataset asli) Durasi: 6 minggu Peran agent: asisten analisis data (pair-analyst). Manusia tetap pemilik keputusan dan penanggung jawab hasil akhir.
1. Latar Belakang dan Tujuan
Dataset US Accidents berisi catatan kecelakaan lalu lintas di Amerika Serikat (sekitar 2016 sampai 2023) dengan atribut waktu, lokasi, cuaca, fitur jalan (misalnya junction, crossing, traffic signal), dan tingkat keparahan (Severity 1 sampai 4).
Tujuan proyek:
1.  Memahami karakteristik data kecelakaan dan kualitas datanya.
2.  Menemukan pola berdasarkan waktu, lokasi, kondisi cuaca, dan kondisi jalan.
3.  Membangun model klasifikasi untuk memprediksi Severity dari data kejadian yang sudah terjadi.
4.  Menyusun interpretasi, rekomendasi, dan dokumentasi yang layak dipublikasikan di GitHub.
Pertanyaan utama: Faktor waktu, lokasi, cuaca, dan jalan apa yang berasosiasi dengan tingkat keparahan kecelakaan, dan seberapa baik Severity dapat diklasifikasikan dari fitur-fitur tersebut?
2. Aturan Data
• Gunakan 500.000 baris saja. Ambil dengan random sampling yang reproducible (misalnya random_state=42) dan catat metode sampling di dokumentasi.
• Cek distribusi Severity sampel dibandingkan dataset penuh agar sampel tidak bias. Jika memakai stratified sampling, tuliskan alasannya.
• Jangan menambah baris dari sumber lain.
• Semua langkah harus dapat diulang (notebook/script berurutan, seed tetap, versi library dicatat).
3. In Scope: Boleh Dilakukan
No
Aktivitas
Keterangan
1
Data understanding dan data profiling
Struktur kolom, tipe data, rentang nilai, missing value, duplikat, distribusi Severity
2
Data cleaning dan preprocessing
Perbaikan tipe data, penanganan missing value dengan alasan metodologis, outlier, encoding, scaling
3
Exploratory Data Analysis (EDA)
Statistik deskriptif, distribusi, hubungan antarvariabel
4
Analisis tren berdasarkan waktu
Per jam, hari, bulan, tahun, siang/malam, pola jam sibuk
5
Analisis lokasi dan distribusi geografis
Per state, city, peta sebaran, hotspot
6
Analisis kondisi cuaca dan jalan
Weather_Condition, Visibility, Temperature, Precipitation, Junction, Traffic_Signal, dll.
7
Data visualization
Grafik yang jelas, berlabel, dan jujur (sumbu tidak menyesatkan)
8
Machine Learning classification
Memprediksi Severity pada data kejadian
9
Model evaluation
Precision, recall, F1 (macro dan per kelas), confusion matrix, ROC-AUC/PR-AUC bila relevan
10
Interpretasi hasil dan rekomendasi
Feature importance, keterbatasan, rekomendasi berbasis bukti
11
Dokumentasi dan publikasi di GitHub
README, struktur repo, notebook bersih, requirements, lisensi dan atribusi dataset
4. Out of Scope: Tidak Boleh Dilakukan
No
Larangan
Alasan / Cara yang Benar
1
Mengarang atau memanipulasi data
Merusak validitas. Semua angka harus berasal dari dataset
2
Mengisi missing value tanpa alasan metodologis
Setiap imputasi harus punya alasan (pola missing, tipe variabel, dampak ke distribusi) dan terdokumentasi. Jika tidak ada alasan kuat, biarkan atau buang kolom/baris dengan justifikasi
3
Menghapus data hanya karena tidak sesuai hasil yang diharapkan
Penghapusan hanya untuk alasan kualitas data (duplikat, nilai mustahil, error pencatatan) dan harus dicatat jumlahnya
4
Mengklaim cuaca sebagai penyebab kecelakaan berdasarkan korelasi
Dataset hanya berisi kejadian kecelakaan, tanpa data pembanding (saat tidak terjadi kecelakaan). Gunakan bahasa "berasosiasi dengan", bukan "menyebabkan"
5
Mengklaim model memprediksi kecelakaan sebelum terjadi
Model hanya memprediksi tingkat keparahan pada kejadian yang sudah tercatat
6
Data leakage (informasi target sebagai fitur)
Lihat daftar kolom berisiko di bagian 5
7
Mengklaim hasil mewakili lalu lintas Indonesia
Data hanya dari Amerika Serikat, dengan infrastruktur, regulasi, dan perilaku berkendara yang berbeda
8
Mengklaim model siap real-time/produksi
Butuh pengujian lanjutan: validasi temporal, monitoring, uji di data baru
9
Menggunakan accuracy saja sebagai ukuran keberhasilan
Severity sangat tidak seimbang. Wajib laporkan F1-macro, recall per kelas, dan confusion matrix
5. Catatan Penting: Risiko Data Leakage dan Bias
Kolom yang berisiko bocor atau tidak tersedia pada saat prediksi (periksa dan putuskan secara eksplisit):
• End_Time, End_Lat, End_Lng, dan turunannya (durasi kecelakaan, jarak).
• Distance(mi): panjang ruas jalan terdampak, dipengaruhi oleh keparahan sehingga berisiko leakage.
• Description: teks bisa memuat informasi dampak kejadian.
• ID dan Source: tidak informatif secara kausal, dan Source bisa membawa bias pencatatan.
Ketentuan tambahan:
• Lakukan split train/test sebelum imputasi, scaling, encoding, dan resampling. Fit hanya pada data train.
• Jika memakai oversampling/undersampling, terapkan hanya pada data train.
• Pertimbangkan split berdasarkan waktu (train pada periode awal, test pada periode akhir) untuk uji yang lebih realistis.
• Beberapa state atau sumber data bisa lebih banyak tercatat karena cakupan pelaporan, bukan karena lebih berbahaya. Tuliskan sebagai keterbatasan.
6. Deliverable per Minggu
Minggu
Fokus
Deliverable
1
Data understanding dan profiling
Notebook profiling, tabel kualitas data, data dictionary
2
Cleaning dan preprocessing
Notebook cleaning, log keputusan cleaning, dataset bersih 500.000 baris (atau jumlah akhir yang dijelaskan)
3
EDA dan tren waktu
Notebook EDA, grafik tren waktu, ringkasan temuan
4
Lokasi, cuaca, dan kondisi jalan
Peta/grafik geografis, analisis cuaca dan jalan dengan bahasa asosiasi
5
Machine Learning dan evaluasi
Baseline dan model utama, laporan evaluasi, cek leakage
6
Interpretasi, rekomendasi, dan GitHub
Laporan akhir, README, repo siap publikasi
7. Prompt Mingguan untuk 
Catatan: ganti isi dalam kurung siku [...] sesuai kondisi kamu. Tempel hasil kode/output ke agent agar bisa memberi umpan balik yang spesifik.
Wajib: akhiri setiap prompt di bawah dengan Prompt Standar Kode (bagian 10) agar kode yang dihasilkan agent modular, bersih, dan tidak menumpuk.
Minggu 1: Data Understanding dan Data Profiling
Tujuan: memahami dataset dan menyiapkan sampel 500.000 baris.
Prompt 1.1 (sampling dan setup)
Saya mengerjakan proyek analisis dataset US Accidents (Kaggle, Sobhan Moosavi). Saya hanya boleh memakai 500.000 baris. Buatkan kode Python (pandas) untuk membaca file CSV secara efisien (gunakan chunk bila perlu), mengambil sampel acak 500.000 baris dengan random_state=42, lalu menyimpannya. Tambahkan pengecekan distribusi Severity pada sampel dibandingkan data penuh agar sampel tidak bias. Jelaskan setiap langkah.
Prompt 1.2 (profiling)
Berdasarkan sampel 500.000 baris, buatkan kode profiling: shape, tipe data, jumlah dan persentase missing value per kolom, jumlah duplikat, statistik deskriptif, jumlah nilai unik kolom kategorikal, dan distribusi Severity. Lalu bantu saya menyusun data dictionary (nama kolom, tipe, arti, catatan kualitas).
Prompt 1.3 (identifikasi risiko)
Dari daftar kolom ini [tempel df.columns dan dtypes], tandai kolom mana yang berpotensi menyebabkan data leakage jika target saya adalah Severity, mana yang tidak tersedia saat prediksi, dan mana yang tidak informatif. Beri alasan untuk setiap kolom. Jangan menghapus apa pun dulu, cukup beri rekomendasi.
Kriteria selesai: sampel tersimpan, data dictionary dan tabel missing value ada, daftar kolom berisiko terdokumentasi.
Minggu 2: Data Cleaning dan Preprocessing
Tujuan: membersihkan data dengan keputusan yang bisa dipertanggungjawabkan.
Prompt 2.1 (strategi missing value)
Ini tabel missing value saya: [tempel]. Untuk setiap kolom dengan missing value, analisis dulu apakah missing-nya acak atau berpola (misalnya terkait state, source, atau waktu), lalu usulkan strategi: dibiarkan, diimputasi (dengan metode apa dan kenapa), atau kolom dibuang. Saya tidak boleh mengisi missing value tanpa alasan metodologis, jadi sertakan alasan dan risiko tiap pilihan.
Prompt 2.2 (cleaning)
Buatkan kode cleaning: konversi Start_Time dan End_Time ke datetime (tangani format dengan pecahan detik), cek nilai mustahil (misalnya suhu atau visibilitas tidak masuk akal, End_Time lebih awal dari Start_Time), cek duplikat, dan standarisasi teks kategorikal. Buat juga log cleaning yang mencatat jumlah baris/nilai yang diubah atau dihapus di tiap langkah beserta alasannya. Jangan hapus data hanya karena tidak sesuai ekspektasi.
Prompt 2.3 (feature engineering dan pipeline)
Buatkan fitur turunan yang aman dari leakage: jam, hari dalam seminggu, bulan, tahun, flag akhir pekan, flag jam sibuk, dan kategori cuaca yang disederhanakan. Tunjukkan juga bagaimana menyusun pipeline preprocessing (imputasi, encoding, scaling) dengan scikit-learn agar fit dilakukan hanya pada data train. Jelaskan kenapa urutan split dan preprocessing penting.
Kriteria selesai: dataset bersih tersimpan, log cleaning lengkap, tidak ada imputasi tanpa justifikasi.
Minggu 3: Exploratory Data Analysis dan Tren Waktu
Tujuan: menemukan pola dasar dan tren berdasarkan waktu.
Prompt 3.1 (EDA umum)
Buatkan kode EDA untuk dataset bersih saya: distribusi Severity, distribusi fitur numerik (histogram dan boxplot), frekuensi fitur kategorikal, dan korelasi antar fitur numerik. Setelah saya tempel output-nya, bantu saya menginterpretasi dengan bahasa hati-hati (asosiasi, bukan sebab-akibat).
Prompt 3.2 (tren waktu)
Buatkan visualisasi tren kecelakaan berdasarkan jam, hari dalam seminggu, bulan, dan tahun, serta perbandingan siang vs malam (Sunrise_Sunset). Tampilkan juga proporsi Severity per jam. Ingatkan saya jika ada artefak (misalnya kenaikan jumlah data karena perubahan sumber/cakupan pencatatan, bukan kenaikan kecelakaan sebenarnya).
Prompt 3.3 (kualitas visualisasi)
Review grafik saya [tempel kode atau deskripsi grafik]: apakah judul, label sumbu, satuan, skala, dan warna sudah jelas dan tidak menyesatkan? Berikan perbaikan konkret.
Kriteria selesai: minimal 6 visualisasi bermutu, ringkasan 5 sampai 7 temuan dengan bahasa asosiasi.
Minggu 4: Lokasi, Cuaca, dan Kondisi Jalan
Tujuan: analisis geografis serta hubungan cuaca dan jalan dengan Severity.
Prompt 4.1 (geografis)
Buatkan analisis distribusi geografis: jumlah kecelakaan per state dan per city (top 10), serta peta sebaran memakai Start_Lat dan Start_Lng (misalnya dengan plotly atau folium, dengan sampel tambahan jika terlalu berat). Tambahkan juga jumlah kecelakaan per kapita hanya jika saya menyediakan data populasi yang valid. Jelaskan bias pelaporan yang mungkin muncul antar state.
Prompt 4.2 (cuaca)
Buatkan analisis hubungan Weather_Condition, Temperature, Visibility, Humidity, Wind_Speed, dan Precipitation dengan Severity. Gunakan tabel proporsi Severity per kategori cuaca dan uji statistik yang sesuai (misalnya chi-square untuk kategorikal, Kruskal-Wallis untuk numerik). Susun kalimat kesimpulan yang tidak mengklaim cuaca sebagai penyebab, dan jelaskan kenapa dataset ini tidak bisa menjawab pertanyaan kausal (tidak ada data pembanding saat tidak terjadi kecelakaan).
Prompt 4.3 (kondisi jalan)
Analisis fitur jalan (Junction, Crossing, Traffic_Signal, Stop, Railway, Roundabout, dll.) terhadap distribusi Severity. Tampilkan dalam grafik yang mudah dibaca dan bantu saya menuliskan temuan dengan bahasa "berasosiasi dengan".
Kriteria selesai: peta dan grafik lokasi, tabel dan uji cuaca/jalan, seluruh klaim berbahasa asosiasi.
Minggu 5: Machine Learning Classification dan Evaluasi
Tujuan: membangun dan mengevaluasi model klasifikasi Severity dengan benar.
Prompt 5.1 (desain eksperimen)
Saya akan memprediksi Severity (target) dari data kecelakaan yang sudah terjadi. Bantu saya mendesain eksperimen: (1) apakah Severity digabung menjadi biner (misalnya ringan vs berat) atau tetap 4 kelas, beserta pro-kontranya, (2) strategi split (acak stratified vs berbasis waktu), (3) daftar fitur final tanpa leakage, (4) penanganan ketidakseimbangan kelas hanya pada data train. Jelaskan alasannya.
Prompt 5.2 (baseline dan model)
Buatkan kode untuk baseline (DummyClassifier dan Logistic Regression) dan minimal dua model lain (misalnya Random Forest dan LightGBM/XGBoost) memakai pipeline scikit-learn. Gunakan cross-validation, simpan hasil tiap model, dan lakukan tuning ringan. Pastikan tidak ada kebocoran dari data test.
Prompt 5.3 (evaluasi)
Buatkan kode evaluasi: classification report (precision, recall, F1 per kelas), F1-macro, F1-weighted, confusion matrix (ternormalisasi), dan ROC-AUC/PR-AUC bila relevan. Saya tidak boleh hanya memakai accuracy. Setelah saya tempel hasilnya, bantu saya menafsirkan: kelas mana yang sulit diprediksi, kenapa, dan apakah model benar-benar lebih baik dari baseline.
Prompt 5.4 (audit leakage)
Audit pipeline saya: [tempel kode]. Cari kemungkinan data leakage (fitur turunan target, preprocessing sebelum split, resampling sebelum split, fitur yang tidak tersedia saat prediksi). Beri daftar temuan dan perbaikannya.
Kriteria selesai: minimal satu baseline dan dua model, laporan evaluasi multi-metrik, audit leakage lolos.
Minggu 6: Interpretasi, Rekomendasi, dan Dokumentasi GitHub
Tujuan: menyimpulkan secara jujur dan mempublikasikan proyek.
Prompt 6.1 (interpretasi model)
Buatkan kode feature importance dan permutation importance (dan SHAP bila memungkinkan) untuk model terbaik saya. Bantu saya menulis interpretasi yang hati-hati: fitur yang penting untuk prediksi tidak sama dengan penyebab kecelakaan.
Prompt 6.2 (rekomendasi dan keterbatasan)
Berdasarkan temuan berikut [tempel ringkasan], susun rekomendasi yang realistis (misalnya area/jam yang perlu perhatian lebih untuk analisis lanjutan) dan bagian Keterbatasan: data hanya dari AS, bias pelaporan, hanya data kejadian, severity bergantung definisi sumber data, model belum diuji real-time, dan hasil tidak mewakili lalu lintas Indonesia.
Prompt 6.3 (README dan repo)
Buatkan struktur repo GitHub dan README untuk proyek ini: judul, ringkasan, dataset dan atribusi (sumber dan lisensi), cara menjalankan, struktur folder, ringkasan metodologi (sampling 500.000 baris, cleaning, fitur, model, metrik), hasil utama, keterbatasan, dan langkah lanjutan. Sertakan juga requirements.txt dan .gitignore (jangan commit file data mentah yang besar).
Prompt 6.4 (review akhir)
Lakukan review akhir terhadap laporan dan README saya [tempel]. Cek: adakah klaim kausal cuaca, klaim prediksi sebelum kejadian, klaim representasi Indonesia, klaim siap real-time, atau pelaporan accuracy saja? Tandai kalimat bermasalah dan beri perbaikannya.
Kriteria selesai: repo publik rapi, README lengkap, bagian keterbatasan jujur, seluruh checklist Out of Scope lolos.
8. Checklist Kepatuhan (Dipakai Tiap Akhir Minggu)
[ ] Hanya memakai 500.000 baris dengan metode sampling yang tercatat.
[ ] Tidak ada data yang dikarang atau dimanipulasi.
[ ] Setiap imputasi punya alasan metodologis tertulis.
[ ] Setiap penghapusan data punya alasan kualitas data dan jumlahnya tercatat.
[ ] Tidak ada klaim sebab-akibat cuaca berdasarkan korelasi.
[ ] Model dijelaskan sebagai prediksi severity pada data kejadian, bukan prediksi kecelakaan.
[ ] Tidak ada leakage (kolom target-related tidak dipakai, split dilakukan sebelum preprocessing).
[ ] Tidak ada klaim mewakili Indonesia.
[ ] Tidak ada klaim siap real-time.
[ ] Evaluasi memakai lebih dari accuracy (F1-macro, recall per kelas, confusion matrix).
[ ] Kode modular (fungsi kecil, modul terpisah di src/), tanpa magic number, tanpa duplikasi, ada type hints dan docstring.
[ ] Notebook hanya memanggil fungsi, tidak berisi logika panjang yang menumpuk.
9. Aturan Kerja Sama dengan agent
agent boleh:
• Menjelaskan konsep, menulis dan memperbaiki kode, mendesain eksperimen, menginterpretasi output yang kamu tempel, mereview laporan dan README.
• Mengingatkan jika ada potensi leakage, bias, atau klaim berlebihan.
agent tidak boleh / harus ditolak:
• Membuat angka, hasil, atau metrik yang tidak berasal dari output nyata kamu.
• Menyatakan hasil analisis sebelum kamu menjalankan kodenya (agent tidak melihat datamu kecuali kamu tempel atau unggah).
• Membantu memanipulasi hasil agar sesuai harapan.
Tanggung jawab kamu: menjalankan kode, memverifikasi output, memahami setiap langkah, dan memastikan laporan akhir jujur terhadap data.
10. Standar Kode: Modular dan Clean Code
Semua kode yang dibuat agent harus modular dan bersih, bukan satu blok panjang yang menumpuk. Aturan ini berlaku untuk setiap prompt di bagian 7.
Aturan wajib:
• Satu tugas, satu fungsi. Fungsi pendek (idealnya di bawah 30 baris) dengan satu tanggung jawab, misalnya load_sample(), clean_timestamps(), build_features(), evaluate_model().
• Jangan menumpuk kode. Satu sel notebook atau satu respons agent hanya berisi satu langkah kecil. Notebook hanya memanggil fungsi, logika ada di modul .py.
• Tanpa duplikasi (DRY). Logika yang dipakai berulang dijadikan fungsi bersama.
• Penamaan jelas. Nama variabel, fungsi, dan file menjelaskan isinya (severity_by_hour, bukan df2 atau tmp).
• Tanpa magic number dan path hardcode. Angka tetap seperti SAMPLE_SIZE = 500_000 dan RANDOM_STATE = 42 ada di config.py, path memakai pathlib.
• Type hints dan docstring singkat pada setiap fungsi: apa input, output, dan tujuannya.
• Komentar menjelaskan alasan (kenapa), bukan mengulang isi kode.
• Hindari state global dan efek samping tersembunyi. Fungsi menerima DataFrame dan mengembalikan DataFrame baru, tidak mengubah data asli diam-diam.
• Gaya konsisten. Ikuti PEP 8, format dengan black dan lint dengan ruff.
• Pipeline scikit-learn untuk preprocessing dan model agar tidak ada leakage dan kode tetap rapi.
• Logging, bukan print berserakan, untuk langkah cleaning (jumlah baris sebelum dan sesudah).
Struktur repo yang disarankan:
us-accidents-analysis/
├── config.py
├── src/
│   ├── data_loader.py
│   ├── cleaning.py
│   ├── features.py
│   ├── visualization.py
│   ├── modeling.py
│   └── evaluation.py
├── notebooks/
│   ├── 01_profiling.ipynb
│   ├── 02_cleaning.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_location_weather.ipynb
│   └── 05_modeling.ipynb
├── tests/
├── requirements.txt
└── README.md
Contoh gaya fungsi yang diharapkan:
from pathlib import Path

import pandas as pd

from config import RANDOM_STATE, SAMPLE_SIZE


def load_sample(csv_path: Path, n_rows: int = SAMPLE_SIZE) -> pd.DataFrame:
    """Baca CSV dan ambil sampel acak reproducible sebanyak n_rows."""
    data = pd.read_csv(csv_path)
    return data.sample(n=n_rows, random_state=RANDOM_STATE)
Prompt Standar Kode (tempel di akhir setiap prompt mingguan):
Tulis kodenya sebagai clean code dan jangan menumpuk. Pecah menjadi fungsi-fungsi kecil dengan satu tanggung jawab, beri type hints dan docstring singkat, gunakan nama yang jelas, hindari magic number dan path hardcode (taruh di config), hindari duplikasi, dan jangan ubah data asli secara diam-diam. Berikan satu langkah per blok kode, lengkap dengan nama file modul tempatnya (misalnya src/cleaning.py), lalu contoh pemanggilannya di notebook. Jelaskan singkat kenapa strukturnya begitu.
11. Kriteria Keberhasilan Proyek
1.  Seluruh item In Scope selesai dan terdokumentasi.
2.  Tidak ada pelanggaran Out of Scope pada laporan dan repo.
3.  Model dievaluasi dengan metrik yang sesuai untuk data tidak seimbang dan dibandingkan dengan baseline.
4.  Analisis dapat direproduksi oleh orang lain dari repo GitHub.
5.  Kesimpulan ditulis dengan bahasa asosiasi dan keterbatasan yang jelas