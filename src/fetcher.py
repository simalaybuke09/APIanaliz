import requests
import json
from typing import List, Dict
import sys


API_URL = "https://jsonplaceholder.typicode.com/posts"
OUTPUT_FILE = "data/raw_posts.json"
TIMEOUT_SECONDS = 10

def fetch_posts(limit: int = 100) -> List[Dict]:
    
    try:
        
        response = requests.get(API_URL, timeout=TIMEOUT_SECONDS)
        
        
        response.raise_for_status()
        
    
        all_posts = response.json()
        
     
        posts = all_posts[:limit]
        

        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            json.dump(posts, f, indent=4)
        
        print(f"✅ {len(posts)} kayıt başarıyla çekildi ve {OUTPUT_FILE} dosyasına kaydedildi.")
        return posts
    
    except requests.exceptions.Timeout:
      
        sys.stderr.write("HATA: İstek zaman aşımına uğradı. API yanıt vermiyor olabilir.\n")
        return []
    
    except requests.exceptions.HTTPError as e:
       
        sys.stderr.write(f"HATA: HTTP isteği başarısız oldu. Durum kodu: {e.response.status_code}\n")
        return []
        
    except requests.exceptions.RequestException as e:
        
        sys.stderr.write(f"HATA: Bir ağ hatası oluştu: {e}\n")
        return []
    
    except json.JSONDecodeError:
        
        sys.stderr.write("HATA: API'den geçersiz JSON formatında yanıt alındı.\n")
        return []
    
    except IOError as e:
        
        sys.stderr.write(f"HATA: Dosyaya yazılırken bir sorun oluştu: {e}\n")
        return []


if __name__ == "__main__":
    fetch_posts(limit=100)