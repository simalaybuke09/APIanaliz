import csv
import json
from typing import Any
import sys
from collections import defaultdict
from .parser import read_and_parse_logs 
from .models import LogRecord 

CSV_OUTPUT = "reports/summary.csv"
JSON_OUTPUT = "reports/summary.json"

def analyze_records(records: list[LogRecord]) -> dict[str, Any]:
    """
    Çözümlenmiş LogRecord listesini alır ve istenen istatistikleri hesaplar.
    """
    stats: dict[str, Any] = {
        "total_logs": len(records),
        "by_level": defaultdict(int),
        "by_user": defaultdict(lambda: {"total": 0, "errors": 0}),
        "error_messages": [] 
    }

    error_records = []
    
    for record in records:
        
        stats["by_level"][record.level] += 1
        
        
        user_id_str = str(record.user_id)
        stats["by_user"][user_id_str]["total"] += 1
        
        
        if record.is_error:
            stats["by_user"][user_id_str]["errors"] += 1
            error_records.append(record)

    error_records.sort(key=lambda x: len(x.message), reverse=True)
    
    stats["top_error_messages"] = [
        rec.message for rec in error_records[:5]
    ]

    
    stats["by_level"] = dict(stats["by_level"])
    stats["by_user"] = dict(stats["by_user"])
    
    return stats


def write_csv_report(stats: dict[str, Any]):

    try:
        with open(CSV_OUTPUT, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)

            
            writer.writerow(['# LEVEL COUNTS'])
            writer.writerow(['level', 'count'])
            for level, count in stats['by_level'].items():
                writer.writerow([level, count])
            
            writer.writerow([])
            

            writer.writerow(['# USER STATISTICS'])
            writer.writerow(['user_id', 'total_logs', 'error_logs'])
            
            for user_id, user_data in stats['by_user'].items():
                writer.writerow([
                    user_id,
                    user_data['total'],
                    user_data['errors']
                ])
                
        print(f"✅ Rapor başarıyla {CSV_OUTPUT} dosyasına CSV formatında yazıldı.")

    except IOError as e:
        sys.stderr.write(f"HATA: CSV raporu yazılırken bir sorun oluştu: {e}\n")


def write_json_report(stats: dict[str, Any]):

    try:
        with open(JSON_OUTPUT, 'w', encoding='utf-8') as f:
           
            json.dump(stats, f, indent=4, ensure_ascii=False)
            
        print(f"✅ Rapor başarıyla {JSON_OUTPUT} dosyasına JSON formatında yazıldı.")

    except IOError as e:
        sys.stderr.write(f"HATA: JSON raporu yazılırken bir sorun oluştu: {e}\n")


def generate_reports():
    
    print("🔄 Log kayıtları okunuyor ve çözümleniyor...")
    records = read_and_parse_logs()
    
    if not records:
        print("ℹ️ Çözümlenecek kayıt bulunamadı. Raporlama atlanıyor.")
        return

    print("🔄 Log kayıtları analiz ediliyor...")
    stats = analyze_records(records)
    
    write_csv_report(stats)
    write_json_report(stats)


if __name__ == "__main__":
    pass