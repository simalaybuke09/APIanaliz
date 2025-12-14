#  API Verisinden Sentetik Log Analizi

## Projenin Amacı

Bu proje, harici bir API'den çekilen post verilerini kullanarak sentetik uygulama logları üretir, bu logları çözer (parse eder) ve analiz sonuçlarını CSV ile JSON formatında raporlar. Projenin temel amacı, bir log analiz sürecinin modüler yapısını Python ile göstermektir.

## Kurulum Adımları

Proje sanal ortam (venv) kullanır ve temel bağımlılığı `requests`'tir.

1.  **Sanal Ortam Oluşturma ve Etkinleştirme:**
    
    python -m venv venv
    
    .\venv\Scripts\activate

2.  **Bağımlılıkları Yükleme:**
    pip install -r requirements.txt


## Çalıştırma Komutları

Proje, kök dizininden bir Python paketi olarak (`python -m src.main`) çalıştırılmalıdır.

| `python -m src.main --fetch` | **Adım 1:** API'den veriyi çeker ve `data/raw_posts.json`'ı oluşturur. |
| `python -m src.main --generate` | **Adım 2:** JSON verisinden sentetik logları üretir ve `data/app.log`'u oluşturur. |
| `python -m src.main --analyze` | **Adım 3/4:** Logları çözümler, analiz eder ve `reports/` klasörüne CSV/JSON raporlarını yazar. |


<img src="C:\Users\oyunc\Downloads\betiködev2\downloads\applog.png"  width="500" height="300">
<img src="C:\Users\oyunc\Downloads\betiködev2\downloads\raw_posts.png"  width="500" height="300">
<img src="C:\Users\oyunc\Downloads\betiködev2\downloads\summarycsv.png"  width="500" height="300">
<img src="C:\Users\oyunc\Downloads\betiködev2\downloads\summaryjson.png"  width="500" height="300">