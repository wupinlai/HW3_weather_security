#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lab 13: EC-01–EC-04 雙軌安全錯誤處理離線單元測試。
"""

import unittest
from error_handler import handle_error, redact_sensitive


class TestErrorHandler(unittest.TestCase):
    def test_EC01_invalid_type(self):
        status, pub, log = handle_error("INVALID_TYPE", event_id="EVT-001", req_id="R02", field="min_temp")
        print(f"EC-01 -> status={status}, pub={pub}, log={log}")
        self.assertEqual(status, 400)
        self.assertEqual(pub["message"], "格式不符")
        self.assertEqual(pub["event_id"], "EVT-001")
        self.assertEqual(log["requirement_id"], "R02")
        self.assertEqual(log["outcome"], "REJECTED")

    def test_EC02_missing_field(self):
        status, pub, log = handle_error("MISSING_FIELD", event_id="EVT-002", req_id="R01", field="location_name")
        print(f"EC-02 -> status={status}, pub={pub}, log={log}")
        self.assertEqual(status, 400)
        self.assertEqual(pub["message"], "資料不完整")
        self.assertEqual(log["field"], "location_name")

    def test_EC03_service_unavailable_with_url_redaction(self):
        raw_err = "Timeout calling https://opendata.cwa.gov.tw/api?Authorization=SECRET_KEY_123&format=JSON"
        status, pub, log = handle_error("SERVICE_UNAVAILABLE", event_id="EVT-003", detail=raw_err)
        print(f"EC-03 -> status={status}, pub={pub}, log={log}")
        self.assertEqual(status, 503)
        self.assertEqual(pub["message"], "稍後再試")
        self.assertNotIn("SECRET_KEY_123", str(pub))
        self.assertNotIn("SECRET_KEY_123", str(log))
        self.assertIn("Authorization=***", log["detail"])

    def test_EC04_unhandled_exception_minimal_disclosure(self):
        status, pub, log = handle_error("INTERNAL_ERROR", event_id="EVT-004", detail="Traceback sqlite3 ...")
        print(f"EC-04 -> status={status}, pub={pub}, log={log}")
        self.assertEqual(status, 500)
        self.assertEqual(pub["message"], "處理失敗")
        self.assertNotIn("Traceback", str(pub))
        self.assertEqual(log["event_category"], "UNHANDLED_EXCEPTION")

    def test_redact_sensitive_helper(self):
        self.assertEqual(
            redact_sensitive("https://example.com?Authorization=ABC&format=JSON"),
            "https://example.com?Authorization=***&format=JSON",
        )


if __name__ == "__main__":
    unittest.main()

