import unittest
from datetime import datetime
from .parser import parse_log_line
from .models import LogRecord

class TestParser(unittest.TestCase):

    def test_successful_parsing(self):
        
       
        line = "[2025-12-09 14:23:15] INFO (user_id=12, post_id=34): Sunt aut facere repellat."
        
        
        expected_record = LogRecord(
            timestamp=datetime(2025, 12, 9, 14, 23, 15),
            level="INFO",
            user_id=12,
            post_id=34,
            message="Sunt aut facere repellat."
        )
        
        
        record = parse_log_line(line)
        
        self.assertIsInstance(record, LogRecord)
        self.assertEqual(record.timestamp, expected_record.timestamp)
        self.assertEqual(record.level, expected_record.level)
        self.assertEqual(record.user_id, expected_record.user_id)
        self.assertEqual(record.post_id, expected_record.post_id)
        self.assertEqual(record.message, expected_record.message)

    def test_invalid_format_returns_none(self):
       
        
        line_bad_time = "2025-12-09 14:23:15 INFO (user_id=12, post_id=34): Message"
        self.assertIsNone(parse_log_line(line_bad_time))
        
        
        line_missing_id = "[2025-12-09 14:23:15] WARNING (user_id=12): Message"
        self.assertIsNone(parse_log_line(line_missing_id))

    def test_error_level_parsing(self):
        line = "[2025-12-10 09:00:00] ERROR (user_id=5, post_id=10): Database connection failed."
        record = parse_log_line(line)
        
        self.assertIsInstance(record, LogRecord)
        self.assertTrue(record.is_error)
        self.assertEqual(record.user_id, 5)
