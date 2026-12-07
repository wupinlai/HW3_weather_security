#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lab 10-2: T01–T06 固定測試矩陣單元測試（離線純資料驗證）
"""

import unittest
from weather_validator import validate_weather_record

BASE_SAMPLE = {
    "location_name": "臺中市",
    "min_temp": 22,
    "max_temp": 28,
    "rain_probability": 20,
    "forecast_start": "2025-01-17T06:00:00",
    "forecast_end": "2025-01-20T06:00:00",
}


class TestMatrixT01ToT06(unittest.TestCase):
    def test_T01_valid_normal(self):
        sample = dict(BASE_SAMPLE)
        ok, errors = validate_weather_record(sample)
        print(f"T01 -> ok={ok}, errors={errors}")
        self.assertTrue(ok)
        self.assertEqual(errors, [])

    def test_T02_pop_lower_bound(self):
        sample = {**BASE_SAMPLE, "rain_probability": 0}
        ok, errors = validate_weather_record(sample)
        print(f"T02 -> ok={ok}, errors={errors}")
        self.assertTrue(ok)
        self.assertEqual(errors, [])

    def test_T03_pop_upper_bound(self):
        sample = {**BASE_SAMPLE, "rain_probability": 100}
        ok, errors = validate_weather_record(sample)
        print(f"T03 -> ok={ok}, errors={errors}")
        self.assertTrue(ok)
        self.assertEqual(errors, [])

    def test_T04_pop_out_of_range(self):
        sample = {**BASE_SAMPLE, "rain_probability": 101}
        ok, errors = validate_weather_record(sample)
        print(f"T04 -> ok={ok}, errors={errors}")
        self.assertFalse(ok)
        self.assertTrue(any("超出範圍" in e for e in errors))

    def test_T05_cross_field_temp_order(self):
        sample = {**BASE_SAMPLE, "min_temp": 28, "max_temp": 22}
        ok, errors = validate_weather_record(sample)
        print(f"T05 -> ok={ok}, errors={errors}")
        self.assertFalse(ok)
        self.assertTrue(any("溫度順序錯誤" in e for e in errors))

    def test_T06_missing_location_name(self):
        sample = dict(BASE_SAMPLE)
        del sample["location_name"]
        ok, errors = validate_weather_record(sample)
        print(f"T06 -> ok={ok}, errors={errors}")
        self.assertFalse(ok)
        self.assertTrue(any("location_name" in e for e in errors))


if __name__ == "__main__":
    unittest.main()

