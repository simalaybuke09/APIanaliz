import json
import random
from datetime import datetime, timedelta

import sys

# Sabitler
INPUT_FILE = "data/raw_posts.json"
OUTPUT_FILE = "data/app.log"
LOG_LEVELS = ["INFO", "WARNING", "ERROR"]

def generate_timestamp(start_date: datetime) -> str:
    """
    Rastgele bir saniye aralığı ekleyerek bir zaman damgası oluşturur.
    Logların sıralı görünmesi için her çağrıda zamanı ilerletir.
    """
    # 2025-12-09 14:23:15 formatına uygun rastgele zaman artışı
    random_seconds = random.randint(1, 120)
    new_date = start_date + timedelta(seconds=random_seconds)
    return new_date.strftime("%Y-%m-%d %H:%M:%S"), new_date

def generate_log_line(post: dict, current_time: datetime) -> tuple[str, datetime]:
    """
    Tek bir post kaydını (dictionary) belirlenen formatta bir log satırına dönüştürür.
    
    Args:
        post: Tek bir post kaydını içeren dictionary.
        current_time: Önceki log satırının zamanı (sıralılık için).
        
    Returns:
        Oluşturulan log satırı (str) ve yeni zaman damgası (datetime).
    """
    
    # 1. Zaman Damgası Oluşturma
    timestamp_str, next_time = generate_timestamp(current_time)
    
    # 2. Rastgele Log Seviyesi Seçme
    level = random.choice(LOG_LEVELS)
    
    # 3. User ID ve Post ID Alma
    user_id = post.get("userId") 
    post_id = post.get("id") 
    
    # 4. Mesaj Metnini Seçme (Rastgele title veya body)
    # Hata seviyesindeyse mesajın uzun olma ihtimalini artırmak için body'yi tercih edebiliriz.
    if level == "ERROR":
        message = post.get("body", "").replace('\n', ' ')
    else:
        message = post.get(random.choice(["title", "body"]), "").replace('\n', ' ') 
        
    # Log satırı formatı: [2025-12-09 14:23:15] INFO (user_id=12, post_id=34): message
    log_line = (
        f"[{timestamp_str}] {level} "
        f"(user_id={user_id}, post_id={post_id}): {message}"
    )
    
    return log_line, next_time


def generate_app_logs():
    """
    raw_posts.json dosyasını okur, her post için log satırları üretir 
    ve data/app.log dosyasına yazar.
    """
    print(f"🔄 {INPUT_FILE} okunuyor...")
    
    try:
        # 1. raw_posts.json dosyasını okuma
        with open(INPUT_FILE, 'r', encoding='utf-8') as f:
            posts = json.load(f) 

        # 2. Log satırlarını üretme
        log_lines = []
        # Başlangıç zamanı, projede verilen örneğe yakın bir tarih seçilebilir
        current_time = datetime(2025, 12, 9, 14, 0, 0)
        
        for post in posts:
            log_line, current_time = generate_log_line(post, current_time) 
            log_lines.append(log_line)

        # 3. data/app.log dosyasına yazma
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write('\n'.join(log_lines) + '\n') 
            
        print(f"✅ Başarıyla {len(log_lines)} log satırı üretildi ve {OUTPUT_FILE} dosyasına yazıldı.")
        
    except FileNotFoundError:
        sys.stderr.write(f"HATA: {INPUT_FILE} dosyası bulunamadı. Lütfen önce --fetch adımını çalıştırın.\n")
    except json.JSONDecodeError:
        sys.stderr.write(f"HATA: {INPUT_FILE} dosyası geçersiz JSON formatında.\n")
    except Exception as e:
        sys.stderr.write(f"HATA: Log üretimi sırasında beklenmeyen bir hata oluştu: {e}\n")


# Modülün direkt çalıştırılması
if __name__ == "__main__":
    # Test amaçlı basit bir post objesi
    test_post = {
        "userId": 1,
        "id": 1,
        "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
        "body": "quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est aut enginar"
    }
    
    # Basit bir test örneği (Fonksiyonel gereksinim: generate_log_line) [cite: 47]
    start_time = datetime(2025, 12, 9, 14, 23, 10)
    line, _ = generate_log_line(test_post, start_time)
    print("\nÖrnek Log Satırı:")
    print(line)
    
    # Tüm logları üretme
    # generate_app_logs()