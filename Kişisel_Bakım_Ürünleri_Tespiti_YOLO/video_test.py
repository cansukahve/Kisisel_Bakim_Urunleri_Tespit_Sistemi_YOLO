import cv2
from ultralytics import YOLO
import os

# 1. Modeli Yükle
model_path = 'best.pt'
video_path = 'test_videosu.mp4'  # Senin videonun adı buraya!

print("🚀 VİDEO TESTİ BAŞLATILIYOR...")

if not os.path.exists(model_path):
    print("❌ HATA: 'best.pt' bulunamadı!")
    exit()

if not os.path.exists(video_path):
    print(f"❌ HATA: '{video_path}' bulunamadı! Lütfen videoyu masaüstüne at.")
    exit()

model = YOLO(model_path)

# 2. Videoyu Aç
cap = cv2.VideoCapture(video_path)

# Video bilgilerini al (Kaydetmek için lazım)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

# Çıktı dosyasını ayarlayalım (Sonucu 'sonuc_videosu.mp4' olarak kaydedecek)
output_path = "islenmis_video.mp4"
writer = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

print("✅ Video işleniyor... (Bitince pencere kapanacak)")
print("👉 Durdurmak istersen 'q' tuşuna bas.")

while cap.isOpened():
    success, frame = cap.read()
    
    if not success:
        print("🎬 Video bitti.")
        break

    # Tahmin Yap
    results = model.predict(source=frame, conf=0.25, save=False, verbose=False)
    
    # Sonucu Kareye Çiz
    annotated_frame = results[0].plot()

    # 1. Ekranda Göster (Canlı İzle)
    cv2.imshow("Video Testi", annotated_frame)
    
    # 2. Dosyaya Kaydet (Hocaya göstermek için)
    writer.write(annotated_frame)

    # 'q' tuşuna basınca çık
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
writer.release()
cv2.destroyAllWindows()

print(f"\n✅ İŞLEM TAMAMLANDI!")
print(f"📁 Boyanmış video şuraya kaydedildi: {os.path.abspath(output_path)}")
input("Çıkmak için Enter'a bas...")