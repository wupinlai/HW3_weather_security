#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lab 11 / 12 強化版：使用 T01–T10 樣本測試 validate_weather() 純函式。
涵蓋：正常、PoP 邊界、越界、溫度一致性、缺欄位、型態錯誤、純空白、時間格式/順序、NaN/Inf 與非 dict 根結構。
"""

import unittest
from validator import validate_weather

BASE_SAMPLE = {
    "location_name": "臺中市",
    "min_temp": 22,
    "max_temp": 28,
    "rain_probability": 20,
    "forecast_start": "2025-01-17T06:00:00",
    "forecast_end": "2025-01-20T06:00:00",
}


class TestValidator(unittest.TestCase):
    def test_T01_valid_normal(self):
        res = validate_weather(dict(BASE_SAMPLE))
        print(f"T01 -> {res}")
        self.assertTrue(res["valid"])
        self.assertEqual(res["errors"], [])

    def test_T02_pop_lower_bound(self):
        res = validate_weather({**BASE_SAMPLE, "rain_probability": 0})
        print(f"T02 -> {res}")
        self.assertTrue(res["valid"])
        self.assertEqual(res["errors"], [])

    def test_T03_pop_upper_bound(self):
        res = validate_weather({**BASE_SAMPLE, "rain_probability": 100})
        print(f"T03 -> {res}")
        self.assertTrue(res["valid"])
        self.assertEqual(res["errors"], [])

    def test_T04_pop_out_of_range(self):
        res = validate_weather({**BASE_SAMPLE, "rain_probability": 101})
        print(f"T04 -> {res}")
        self.assertFalse(res["valid"])
        self.assertEqual(res["errors"][0]["code"], "OUT_OF_RANGE")

    def test_T05_temp_inconsistent(self):
        res = validate_weather({**BASE_SAMPLE, "min_temp": 28, "max_temp": 22})
        print(f"T05 -> {res}")
        self.assertFalse(res["valid"])
        self.assertEqual(res["errors"][0]["code"], "INCONSISTENT_RANGE")

    def test_T06_missing_location_name(self):
        sample = dict(BASE_SAMPLE)
        del sample["location_name"]
        res = validate_weather(sample)
        print(f"T06 -> {res}")
        self.assertFalse(res["valid"])
        self.assertEqual(res["errors"][0]["code"], "MISSING_FIELD")

    def test_T07_type_check_numeric_fields(self):
        res = validate_weather({**BASE_SAMPLE, "min_temp": "22°C", "rain_probability": True})
        print(f"T07 -> {res}")
        self.assertFalse(res["valid"])
        codes = [e["code"] for e in res["errors"]]
        self.assertEqual(codes, ["INVALID_TYPE", "INVALID_TYPE"])

    def test_T08_whitespace_location_name_rejected(self):
        res = validate_weather({**BASE_SAMPLE, "location_name": "   \t "})
        print(f"T08 -> {res}")
        self.assertFalse(res["valid"])
        self.assertEqual(res["errors"][0]["code"], "INVALID_VALUE")

    def test_T09_forecast_time_invalid_and_order_rejected(self):
        res_order = validate_weather({
            **BASE_SAMPLE,
            "forecast_start": "2025-01-20T06:00:00",
            "forecast_end": "2025-01-17T06:00:00",
        })
        print(f"T09a -> {res_order}")
        self.assertFalse(res_order["valid"])
        self.assertEqual(res_order["errors"][0]["code"], "INCONSISTENT_RANGE")

        res_fmt = validate_weather({**BASE_SAMPLE, "forecast_start": "not-a-date"})
        print(f"T09b -> {res_fmt}")
        self.assertFalse(res_fmt["valid"])
        self.assertEqual(res_fmt["errors"][0]["code"], "INVALID_FORMAT")

    def test_T10_nan_inf_and_non_dict_rejected(self):
        res_nan = validate_weather({**BASE_SAMPLE, "min_temp": float("nan"), "max_temp": float("inf")})
        print(f"T10a -> {res_nan}")
        self.assertFalse(res_nan["valid"])
        self.assertEqual([e["code"] for e in res_nan["errors"]], ["INVALID_TYPE", "INVALID_TYPE"])

        res_root = validate_weather(["not", "a", "dict"])
        print(f"T10b -> {res_root}")
        self.assertFalse(res_root["valid"])
        self.assertEqual(res_root["errors"][0]["code"], "INVALID_STRUCTURE")


if __name__ == "__main__":
    unittest.main()
