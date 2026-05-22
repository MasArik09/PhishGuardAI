import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

def main():
    # 1. Load data dari 'dataset/phishing_urls.csv'
    data_path = os.path.join('dataset', 'phishing_urls.csv')
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset file tidak ditemukan di {data_path}. Jalankan 'generate_phishing_dataset.py' terlebih dahulu.")
    
    print(f"Membaca dataset dari: {data_path}")
    df = pd.read_csv(data_path)
    
    # 2. Pisahkan Fitur (X) dan Label (y)
    X = df.drop(columns=['label'])
    y = df['label']
    
    # 3. Bagi data menjadi Training Set dan Testing Set (80:20)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print("Pembagian dataset berhasil:")
    print(f"  - Data Training: {X_train.shape[0]} baris")
    print(f"  - Data Testing: {X_test.shape[0]} baris")
    
    # 4. Latih model menggunakan 'RandomForestClassifier'
    print("Melatih model RandomForestClassifier...")
    model = RandomForestClassifier(random_state=42, n_estimators=100)
    model.fit(X_train, y_train)
    
    # 5. Evaluasi model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print("\n=== Hasil Evaluasi Model ===")
    print(f"Akurasi Keseluruhan: {accuracy:.4f}")
    print("\nLaporan Klasifikasi (Classification Report):")
    print(classification_report(y_test, y_pred, target_names=['Safe', 'Phishing']))
    
    print("Kontribusi Fitur (Feature Importances):")
    for col, imp in zip(X.columns, model.feature_importances_):
        print(f"  - Fitur '{col}': {imp:.4f}")
        
    # 6. Simpan model terlatih ke dalam file 'src/phish_model.pkl' menggunakan joblib
    model_output_dir = 'src'
    os.makedirs(model_output_dir, exist_ok=True)
    model_output_path = os.path.join(model_output_dir, 'phish_model.pkl')
    
    print(f"\nMenyimpan model terlatih ke: {model_output_path}")
    joblib.dump(model, model_output_path)
    print("Model berhasil disimpan!")

if __name__ == "__main__":
    main()
