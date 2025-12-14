import re
from datetime import datetime
from typing import Union, Optional
import sys
from .models import LogRecord 


LOG_FILE = "data/app.log"


LOG_PATTERN = re.compile(
    r"^\[(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]\s+" 
    r"(?P<level>INFO|WARNING|ERROR)\s+"                             
    r"\(user_id=(?P<user_id>\d+),\s*post_id=(?P<post_id>\d+)\):\s+" 
    r"(?P<message>.*)$"                                             
)

def parse_log_line(line: str) -> "Optional[LogRecord]":
    """
    Bir log satırını çözümleyerek LogRecord nesnesi döndürür.
    Hatalı satır gelirse None döner. 
    """
    match = LOG_PATTERN.match(line.strip())
    
    if match:
        try:
            data = match.groupdict()
            
            timestamp = datetime.strptime(data['timestamp'], "%Y-%m-%d %H:%M:%S")
            
            user_id = int(data['user_id'])
            post_id = int(data['post_id'])
            
            return LogRecord(
                timestamp=timestamp,
                level=data['level'],
                user_id=user_id,
                post_id=post_id,
                message=data['message'].strip()
            )
        except ValueError as e:
            
            return None
    else:
        
        return None

def read_and_parse_logs() -> list[LogRecord]:

    parsed_records = []
    
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            for line_number, line in enumerate(f, 1):
                record = parse_log_line(line)
                if record:
                    parsed_records.append(record)
                
                
        print(f"✅ Log dosyası başarıyla okundu. Toplam {len(parsed_records)} geçerli kayıt çözümlendi.")
        return parsed_records

    except FileNotFoundError:
        sys.stderr.write(f"HATA: {LOG_FILE} dosyası bulunamadı. Lütfen önce --generate adımını çalıştırın.\n")
        return []
    except IOError as e:
        sys.stderr.write(f"HATA: Log dosyasını okurken bir sorun oluştu: {e}\n")
        return []


if __name__ == "__main__":
    
    sample_line = "[2025-12-09 14:23:15] INFO (user_id=12, post_id=34): sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
    record = parse_log_line(sample_line)
    print(f"\nBaşarılı Çözümleme: {record}")
    
    
    bad_line = "2025/12/09 INFO user_id=12: Hatalı format"
    record_bad = parse_log_line(bad_line)
    print(f"Hatalı Çözümleme (None beklenir): {record_bad}")
    