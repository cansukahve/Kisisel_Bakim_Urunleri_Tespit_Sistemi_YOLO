# 💄 Kişisel Bakım Ürünleri Tespit Sistemi (YOLOv8)


Bu proje, **YOLOv8 (You Only Look Once)** mimarisi kullanılarak geliştirilmiş bir nesne tespit sistemidir. Kişisel bakım ve kozmetik ürünlerini hem **gerçek zamanlı** hem de video/fotoğraf üzerinden yüksek doğrulukla tespit edebilir.

## 🎯 Proje Amacı
Kullanıcının kameraya gösterdiği veya sisteme yüklediği kozmetik ürünlerini saniyeler içinde sınıflandırmak ve etiketlemek. Perakende sektörü, stok takibi veya akıllı ayna uygulamaları için bir prototip niteliğindedir.

## 🚀 Özellikler
* **Canlı Tespit:** Web kamerası üzerinden anlık nesne tanıma.
* **Video Analizi:** `.mp4` formatındaki videolarda kare kare analiz.
* **Yüksek Performans:** YOLOv8n modeli ile hızlı ve optimize sonuçlar.
* **Görselleştirme:** Tespit edilen ürünler için çerçeve (bounding box) ve güven skoru (confidence score) gösterimi.

## 📂 Proje İçeriği ve Dosyalar
Bu depoda yer alan temel dosyalar:

* `best.pt`: Eğitilmiş yapay zeka modeli (Ağırlık dosyası).
* `test_kamera.py`: Web kamerasını açarak canlı test yapan kod.
* `video_test.py`: `test_videosu.mp4` dosyasını işleyerek sonuç videosu oluşturur.
* `dosya_test.py`: Tekil resim dosyaları üzerinde test yapar.
* `islenmis_video.mp4`: Modelin tespit yaptığı örnek video çıktısı.
* `results.png` & `confusion_matrix.png`: Modelin eğitim başarı grafikleri.

## 🛠️ Kurulum ve Çalıştırma

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin:

**1. Gerekli Kütüphaneleri Yükleyin:**
Terminalde şu kodu çalıştırın:
```bash
pip install ultralytics opencv-python
2. Projeyi İndirin (Clone):

Bash
git clone [https://github.com/cansukahve/Kisisel_Bakim_Urunleri_Tespit_Sistemi_YOLO.git](https://github.com/cansukahve/Kisisel_Bakim_Urunleri_Tespit_Sistemi_YOLO.git)
cd Kisisel_Bakim_Urunleri_Tespit_Sistemi_YOLO
3. Test Kodlarını Çalıştırın:

Web Kamerası Testi İçin:(Bilgisayarınızın kamerasını açar ve canlı tespit yapar)

Bash
python test_kamera.py
Video Testi İçin:(Klasördeki test videosunu işler)

Bash
python video_test.py
Resim Testi İçin:

Bash
python dosya_test.py
