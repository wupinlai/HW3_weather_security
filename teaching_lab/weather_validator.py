#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lab 10 純資料驗證模組（離線教學範例）
依 weather_forecasts 資料契約檢查：必填欄位、型態、非空文字、溫度順序、降雨機率範圍與時間順序。
不發送任何 HTTP 請求，不修改原始 API 或資料庫。
"""

from datetime import datetime
import math
from typing import Any, Dict, List, Tuple

REQUIRED_FIELDS = (
    "location_name",
    "min_temp",
    "max_temp",
    "rain_probability",
    "forecast_start",
    "forecast_end",
)


def _is_real_number(value: Any) -> bool:
    """檢查是否為有效的 int/float（排除 bool、NaN 與 Inf）。"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return math.isfinite(float(value))


def _parse_datetime(value: Any) -> datetime | None:
    """解析 ISO 8601 或常見日期時間字串。"""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    try:
        return datetime.fromisoformat(text)
    except ValueError:
        return None


def validate_weather_record(record: Any) -> Tuple[bool, List[str]]:
    """
    依資料契約驗證單筆教學天氣 JSON 紀錄。

    Returns:
        (is_valid, errors): is_valid 為 True 代表通過並接受資料；
                            False 代表拒絕並回傳錯誤原因清單。
    """
    errors: List[str] = []

    if not isinstance(record, dict):
        return False, ["資料根結構必須為 JSON Object (dict)。"]

    # 1. 檢查必填欄位是否存在且不為 None
    for field in REQUIRED_FIELDS:
        if field not in record or record[field] is None:
            errors.append(f"缺少必要欄位: {field}")

    if errors:
        return False, errors

    # 2. location_name: 非空文字（去除空白後長度 > 0）
    loc = record["location_name"]
    if not isinstance(loc, str) or len(loc.strip()) == 0:
        errors.append("location_name 必須為去除空白後長度 > 0 的文字。")

    # 3. min_temp / max_temp: 數值且 max_temp >= min_temp
    min_t = record["min_temp"]
    max_t = record["max_temp"]
    min_ok = _is_real_number(min_t)
    max_ok = _is_real_number(max_t)
    if not min_ok:
        errors.append("min_temp 型態錯誤，必須為數值 (int/float)。")
    if not max_ok:
        errors.append("max_temp 型態錯誤，必須為數值 (int/float)。")
    if min_ok and max_ok and float(max_t) < float(min_t):
        errors.append(f"溫度順序錯誤: max_temp ({max_t}) 不可小於 min_temp ({min_t})。")

    # 4. rain_probability: 0-100 數值（包含 0 與 100）
    pop = record["rain_probability"]
    if not _is_real_number(pop):
        errors.append("rain_probability 型態錯誤，必須為數值 (int/float)。")
    elif not (0 <= float(pop) <= 100):
        errors.append(f"rain_probability 超出範圍 (0–100): {pop}")

    # 5. forecast_start < forecast_end
    start_dt = _parse_datetime(record["forecast_start"])
    end_dt = _parse_datetime(record["forecast_end"])
    if start_dt is None:
        errors.append("forecast_start 格式錯誤，無法解析為有效日期時間。")
    if end_dt is None:
        errors.append("forecast_end 格式錯誤，無法解析為有效日期時間。")
    if start_dt is not None and end_dt is not None and start_dt >= end_dt:
        errors.append("時間順序錯誤: forecast_start 必須早於 forecast_end。")

    return len(errors) == 0, errors

