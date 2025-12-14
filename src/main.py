import argparse
import sys
import os

from .fetcher import fetch_posts
from .log_generator import generate_app_logs
from .report import generate_reports

def setup_project_directories():

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "data")
    reports_path = os.path.join(base_dir, "reports")
    
    os.makedirs(data_path, exist_ok=True)
    os.makedirs(reports_path, exist_ok=True)

def main():

    parser = argparse.ArgumentParser(
        description="Post Log Analiz Aracı: API'den veri çeker, sentetik log üretir ve analiz raporları hazırlar.",
        epilog="Kullanım örnekleri için README.md dosyasını inceleyiniz."
    )
    
    parser.add_argument(
        '--fetch', 
        action='store_true',
        help="API'den postları çeker ve data/raw_posts.json dosyasını günceller." 
    )
    parser.add_argument(
        '--generate', 
        action='store_true',
        help="raw_posts.json dosyasından log üretir ve data/app.log dosyasını oluşturur." 
    )
    parser.add_argument(
        '--analyze', 
        action='store_true',
        help="app.log dosyasını çözümleyip istatistikleri hesaplar ve raporları (CSV/JSON) üretir." 
    )

    args = parser.parse_args()
    
    
    if not (args.fetch or args.generate or args.analyze):
        parser.print_help(sys.stderr)
        sys.exit(1)
        
    
    setup_project_directories()
    
    if args.fetch:
        print("\n=== Adım 1: Veri Çekme (Fetcher) ===")
        fetch_posts(limit=100) 
        
    if args.generate:
        print("\n=== Adım 2: Sentetik Log Üretimi (Generator) ===")
        generate_app_logs()
        
    if args.analyze:
        print("\n=== Adım 3 & 4: Log Çözümleme ve Raporlama (Parser & Report) ===")
        generate_reports()

    print("\n✅ İşlem tamamlandı.")


if __name__ == "__main__":
    main()