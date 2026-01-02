from ultralytics import YOLO
import cv2

# --- AYARLAR ---
# Model dosyasının adı (Masaüstünde yan yana olmalılar)
model_yolu = "best.pt" 

# Güven Eşiği (%50 ve üzeri eminse göstersin)
guven_orani = 0.25

# --------------------------

print("Model yükleniyor... Lütfen bekleyin.")
try:
    model = YOLO(model_yolu)
except Exception as e:
    print(f"HATA: Model dosyası bulunamadı! '{model_yolu}' dosyasının masaüstünde olduğundan emin misin?")
    print(f"Hata detayı: {e}")
    exit()

# Kamerayı aç (0 varsayılan kameradır)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("HATA: Kamera açılamadı! Başka bir program kamerayı kullanıyor olabilir.")
    exit()

print("✅ KAMERA AÇILDI! Çıkmak için klavyeden 'q' tuşuna bas.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Görüntü alınamıyor...")
        break

    # Modeli çalıştır
    results = model(frame, conf=guven_orani)

    # Sonuçları çiz
    annotated_frame = results[0].plot()

    # Ekranda göster
    cv2.imshow("YOLOv8 Test (Cikis: q)", annotated_frame)

    # 'q' tuşuna basınca çık
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()