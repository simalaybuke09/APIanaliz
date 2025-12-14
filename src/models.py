from datetime import datetime


class LogRecord:

    def __init__(self, timestamp: datetime, level: str, user_id: int, post_id: int, message: str):
        self.timestamp = timestamp
        self.level = level
        self.user_id = user_id
        self.post_id = post_id
        self.message = message

    @property
    def is_error(self) -> bool:
  
        return self.level == "ERROR"

    def __str__(self) -> str:
        
        return (
            f"[{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] "
            f"{self.level:<7} (User: {self.user_id}, Post: {self.post_id}): "
            f"{self.message[:50]}..."
        )

    def __repr__(self) -> str:
        
        return (
            f"LogRecord("
            f"timestamp={repr(self.timestamp)}, level='{self.level}', "
            f"user_id={self.user_id}, post_id={self.post_id}, message='{self.message[:20]}...'"
            f")"
        )


if __name__ == "__main__":
    test_time = datetime(2025, 12, 14, 14, 30, 0)
    
    log_info = LogRecord(test_time, "INFO", 5, 20, "Post okuma işlemi başarılı.")
    print(log_info) 
    print(repr(log_info)) 
    print(f"Hata mı? {log_info.is_error}")

    
    log_error = LogRecord(test_time, "ERROR", 10, 45, "Veritabanı bağlantı hatası: Timeout.")
    print(f"Hata mı? {log_error.is_error}")