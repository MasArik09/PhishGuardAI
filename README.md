# 🛡️ PhishGuardAI - URL Phishing Predictor

[![Developed with](https://img.shields.io/badge/Developed%20with-Antigravity%20v2.0.1-blueviolet?style=for-the-badge)](https://github.com/google-deepmind)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org)
[![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)

**PhishGuardAI** adalah aplikasi pendeteksi URL Phishing berbasis Machine Learning yang dirancang untuk menganalisis dan mendeteksi apakah suatu tautan (URL) aman atau merupakan indikasi phishing secara real-time. Dengan memanfaatkan algoritma **RandomForestClassifier**, sistem ini mampu mengenali pola-pola manipulasi URL dengan akurasi yang sangat tinggi.

---

## ✨ Fitur URL yang Diekstrak

Aplikasi ini menggunakan teknik rekayasa fitur (*feature engineering*) real-time untuk mengekstrak 4 metrik penting dari string URL:

1. **📏 Panjang URL (`url_length`)**: 
   URL phishing cenderung jauh lebih panjang dibandingkan URL aman karena sering menyisipkan subdomain manipulatif, parameter tambahan, atau pengalihan berlapis untuk mengelabui korban.
2. **📧 Simbol At (`having_at_symbol`)**:
   Penggunaan karakter `@` dalam URL sering kali digunakan oleh pelaku kejahatan siber untuk mengarahkan pengguna ke server lain, di mana teks sebelum `@` diabaikan oleh browser dan teks setelah `@` adalah tujuan sebenarnya dari request tersebut.
3. **💬 Jumlah Titik (`count_dots`)**:
   Banyaknya jumlah titik dalam URL mengindikasikan adanya penggunaan subdomain bertumpuk (seperti `login.paypal.com.secure-update.com`) untuk meniru domain asli milik lembaga resmi.
4. **🔒 Protokol HTTPS (`is_https`)**:
   Memeriksa apakah URL menggunakan enkripsi aman `https://`. Meskipun saat ini beberapa situs phishing menggunakan HTTPS gratis, ketiadaan HTTPS (`http://`) pada halaman login merupakan indikator bahaya yang sangat kuat.

---

## 🧠 Cara Kerja Algoritma RandomForestClassifier

**RandomForestClassifier** adalah algoritma pembelajaran terbimbing (*supervised learning*) berbasis *Ensemble Learning* yang bekerja dengan membangun beberapa pohon keputusan (*Decision Trees*) selama fase pelatihan.

1. **Pembentukan Beberapa Decision Tree**: 
   Algoritma membuat kumpulan pohon keputusan secara independen. Setiap pohon dilatih menggunakan sampel acak dari data latih (*Bootstrap Aggregating* atau *Bagging*).
2. **Pemilihan Fitur Acak**: 
   Saat membagi node pada setiap pohon, algoritma hanya mempertimbangkan subset fitur acak. Hal ini membuat model sangat tangguh terhadap *overfitting* dan meningkatkan kemampuan generalisasinya.
3. **Voting Mayoritas (Majority Voting)**:
   Ketika URL baru diinput, setiap pohon keputusan di dalam "hutan" (forest) akan memberikan klasifikasinya sendiri (Aman atau Phishing). Hasil akhir ditentukan berdasarkan suara terbanyak (*majority vote*) dari seluruh pohon keputusan tersebut, lengkap dengan kalkulasi probabilitas/kepercayaan (*confidence level*).

---

## 📁 Struktur Direktori

```text
PhishGuardAI/
├── dataset/
│   ├── .gitkeep
│   └── phishing_urls.csv     # Dataset simulasi URL
├── src/
│   ├── features.py           # Modul ekstraksi fitur
│   ├── train.py              # Script latih model & evaluasi
│   └── phish_model.pkl       # Serialized model RandomForest
├── .gitignore
├── generate_phishing_dataset.py
├── main.py                   # Entry point aplikasi interaktif
├── README.md
└── requirements.txt
```

---

## 🚀 Panduan Instalasi & Penggunaan

### 1. Kloning Repositori
```bash
git clone https://github.com/MasArik09/PhishGuardAI.git
cd PhishGuardAI
```

### 2. Instalasi Dependensi
Pastikan Python 3.10+ sudah terpasang, lalu jalankan:
```bash
pip install -r requirements.txt
```

### 3. Generate Dataset Simulasi (Opsional)
Jika Anda ingin membuat ulang dataset simulasi:
```bash
python generate_phishing_dataset.py
```

### 4. Jalankan Detektor Interaktif
Jalankan aplikasi utama untuk mendeteksi URL secara interaktif:
```bash
python main.py
```

---

## 📊 Hasil Evaluasi Model

Model RandomForestClassifier dilatih menggunakan rasio **80:20** (Training:Testing) dan berhasil memperoleh performa luar biasa berikut:

* **Akurasi Keseluruhan**: **98.50%**
* **Presisi Phishing**: **100%** (Sangat akurat dalam meminimalkan alarm palsu/false positives)
* **Kontribusi Fitur Paling Berpengaruh**:
  - `url_length` (62.75%)
  - `count_dots` (29.00%)
  - `is_https` (7.58%)
  - `having_at_symbol` (0.67%)
