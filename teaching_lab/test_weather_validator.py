#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lab 10 純資料驗證函式之離線單元測試（不發送任何 HTTP 請求）。
"""

import unittest
from weather_validator import validate_weather_record


def make_valid_record() -> dict:
    return {
        "location_name": "臺中市",
        "min_temp": 22,
        "max_temp": 28,
        "rain_probability": 20,
        "forecast_start": "2025-01-17T06:00:00",
        "forecast_end": "2025-01-20T06:00:00",
    }


class TestWeatherValidator(unittest.TestCase):
    def test_valid_record_accepted(self):
        ok, errors = validate_weather_record(make_valid_record())
        self.assertTrue(ok)
        self.assertEqual(errors, [])

    def test_boundary_values_accepted(self):
        rec = make_valid_record()
        rec["min_temp"] = 20.5
        rec["max_temp"] = 20.5
        rec["rain_probability"] = 0
        ok0, err0 = validate_weather_record(rec)
        self.assertTrue(ok0, err0)

        rec["rain_probability"] = 100
        ok100, err100 = validate_weather_record(rec)
        self.assertTrue(ok100, err100)

    def test_missing_required_fields_rejected(self):
        rec = make_valid_record()
        del rec["location_name"]
        del rec["max_temp"]
        ok, errors = validate_weather_record(rec)
        self.assertFalse(ok)
        self.assertTrue(any("location_name" in e for e in errors))
        self.assertTrue(any("max_temp" in e for e in errors))

    def test_whitespace_location_name_rejected(self):
        rec = make_valid_record()
        rec["location_name"] = "   "
        ok, errors = validate_weather_record(rec)
        self.assertFalse(ok)
        self.assertTrue(any("location_name" in e for e in errors))

    def test_temperature_order_error_rejected(self):
        rec = make_valid_record()
        rec["min_temp"] = 30
        rec["max_temp"] = 25
        ok, errors = validate_weather_record(rec)
        self.assertFalse(ok)
        self.assertTrue(any("溫度順序錯誤" in e for e in errors))

    def test_rain_probability_out_of_range_rejected(self):
        for bad_pop in (-1, 101):
            rec = make_valid_record()
            rec["rain_probability"] = bad_pop
            ok, errors = validate_weather_record(rec)
            self.assertFalse(ok)
            self.assertTrue(any("超出範圍" in e for e in errors))

    def test_type_mismatch_rejected(self):
        rec = make_valid_record()
        rec["min_temp"] = "22°C"
        rec["rain_probability"] = "20%"
        ok, errors = validate_weather_record(rec)
        self.assertFalse(ok)
        self.assertTrue(any("min_temp 型態錯誤" in e for e in errors))
        self.assertTrue(any("rain_probability 型態錯誤" in e for e in errors))

        rec_bool = make_valid_record()
        rec_bool["rain_probability"] = True
        ok_bool, _ = validate_weather_record(rec_bool)
        self.assertFalse(ok_bool)

    def test_time_order_error_rejected(self):
        rec = make_valid_record()
        rec["forecast_start"] = "2025-01-20T06:00:00"
        rec["forecast_end"] = "2025-01-17T06:00:00"
        ok, errors = validate_weather_record(rec)
        self.assertFalse(ok)
        self.assertTrue(any("時間順序錯誤" in e for e in errors))


if __name__ == "__main__":
    unittest.main()

