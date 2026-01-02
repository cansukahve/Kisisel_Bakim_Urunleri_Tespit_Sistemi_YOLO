from ultralytics import YOLO
import cv2
import glob
import os
import time

print("🚀 SİSTEM BAŞLATILIYOR...")

# 1. Modeli Yükle
model_path = 'best.pt'
if not os.path.exists(model_path):
    print("❌ HATA: 'best.pt' dosyası bulunamadı!")
    input("Çıkmak için Enter'a bas...")
    exit()

model = YOLO(model_path)

# 2. Resim Klasörünü Tara
base_folder = "Test_Fotograflari"
images = glob.glob(f"{base_folder}/*.png") + \
         glob.glob(f"{base_folder}/*.jpg") + \
         glob.glob(f"{base_folder}/*.jpeg") + \
         glob.glob(f"{base_folder}/*.PNG") + \
         glob.glob(f"{base_folder}/*.JPG")

print(f"📂 Klasör: {base_folder}")
print(f"🔢 Bulunan Toplam Dosya: {len(images)}")

if not images:
    print("❌ Klasörde hiç resim yok! Lütfen kontrol et.")
else:
    print("✅ Test Başlıyor! (Bozuk resimler otomatik atlanacak)")
    time.sleep(2) 

    for i, img_path in enumerate(images):
        file_name = os.path.basename(img_path)
        print(f"\n📸 [{i+1}/{len(images)}] İşleniyor: {file_name}")
        
        # --- GÜVENLİK KONTROLÜ ---
        # Önce OpenCV ile açmayı dene, açılmazsa YOLO'ya hiç gönderme
        check_img = cv2.imread(img_path)
        if check_img is None:
            print(f"   ⚠️ UYARI: '{file_name}' dosyası bozuk veya okunamıyor! -> ATLANDI.")
            continue # Döngünün başına dön, sonraki resme geç
        # -------------------------

        try:
            # Tahmin Yap
            results = model.predict(source=img_path, conf=0.25, save=True, verbose=False)
            result_plot = results[0].plot()
            
            # Resmi Göster
            cv2.imshow("Otomatik Test (Cikis icin 'q')", result_plot)
            
            # 2 saniye bekle (2000 ms)
            key = cv2.waitKey(2000) 
            
            if key == ord('q'):
                print("🛑 Kullanıcı çıkış yaptı.")
                break
                
        except Exception as e:
            print(f"   ❌ Beklenmedik bir hata oluştu: {e}")
            continue

    cv2.destroyAllWindows()
    print("\n✅ TEST TAMAMLANDI.")
    print("📁 Başarılı sonuçlar 'runs/segment' klasörüne kaydedildi.")

input("\nProgramı kapatmak için ENTER tuşuna bas...")