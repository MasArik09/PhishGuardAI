import os
import sys
import pandas as pd
import joblib

# 2. Fungsi untuk mengekstrak fitur secara real-time dari string URL
def extract_features(url: str):
    url_length = len(url)
    having_at_symbol = 1 if '@' in url else 0
    count_dots = url.count('.')
    is_https = 1 if url.lower().startswith('https://') else 0
    
    return {
        'url_length': url_length,
        'having_at_symbol': having_at_symbol,
        'count_dots': count_dots,
        'is_https': is_https
    }

def main():
    print("==================================================")
    print("      PhishGuardAI - Deteksi URL Phishing        ")
    print("==================================================")
    
    model_path = os.path.join('src', 'phish_model.pkl')
    
    # 1. Jalankan proses training jika file model belum ada
    if not os.path.exists(model_path):
        print("\n[INFO] Model 'src/phish_model.pkl' tidak ditemukan.")
        print("[INFO] Menjalankan proses training model otomatis...\n")
        try:
            from src.train import main as train_main
            train_main()
            print("\n[SUCCESS] Training selesai! Memuat model...\n")
        except Exception as e:
            print(f"[ERROR] Gagal menjalankan training: {e}")
            sys.exit(1)
            
    # Muat model yang telah disimpan
    try:
        model = joblib.load(model_path)
    except Exception as e:
        print(f"[ERROR] Gagal memuat model: {e}")
        sys.exit(1)
        
    print("\nModel PhishGuardAI berhasil dimuat dan siap digunakan!")
    print("Ketik 'exit' atau 'q' untuk keluar dari program.\n")
    
    # 3. Interface terminal interaktif (input loop)
    while True:
        try:
            url = input("Masukkan URL yang ingin dianalisis: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nTerima kasih telah menggunakan PhishGuardAI. Sampai jumpa!")
            break
            
        if not url:
            continue
        if url.lower() in ['exit', 'q']:
            print("\nTerima kasih telah menggunakan PhishGuardAI. Sampai jumpa!")
            break
            
        # Ekstraksi fitur real-time
        features = extract_features(url)
        features_df = pd.DataFrame([features])
        
        # Prediksi label dan probabilitas
        prediction = model.predict(features_df)[0]
        probabilities = model.predict_proba(features_df)[0]
        
        # Tampilkan detail fitur
        print("-" * 50)
        print("Analisis Fitur URL:")
        print(f"  - Panjang URL      : {features['url_length']} karakter")
        print(f"  - Simbol '@'       : {'Ada (Indikasi Bahaya!)' if features['having_at_symbol'] else 'Tidak Ada'}")
        print(f"  - Jumlah Titik     : {features['count_dots']}")
        print(f"  - Protokol HTTPS   : {'Ya (Aman)' if features['is_https'] else 'Tidak (Indikasi Bahaya!)'}")
        print("-" * 50)
        
        # Tampilkan hasil prediksi
        if prediction == 1:
            prob = probabilities[1] * 100
            print("HASIL: \033[91mPERINGATAN: INDIKASI PHISHING!\033[0m")
            print(f"Tingkat Keyakinan (Confidence): {prob:.2f}%")
        else:
            prob = probabilities[0] * 100
            print("HASIL: \033[92mAMAN\033[0m")
            print(f"Tingkat Keyakinan (Confidence): {prob:.2f}%")
        print("==================================================\n")

if __name__ == "__main__":
    main()
