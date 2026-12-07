#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lab 11 最小安全修正：獨立教學資料驗證模組（純函式，非正式 API）
實作 validate_weather()：
  - 單一職責：僅負責結構檢查與數值規則驗證
  - 固定錯誤格式：回傳標準錯誤代碼與簡短訊息，不記錄任何秘密或敏感資料
"""

from datetime import datetime
import math
from typing import Any, Dict, List

REQUIRED_FIELDS = (
    "location_name",
    "min_temp",
    "max_temp",
    "rain_probability",
    "forecast_start",
    "forecast_end",
)


def _is_number(value: Any) -> bool:
    """檢查是否為有限數值（排除 bool、NaN、Inf）。"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return math.isfinite(float(value))


def _parse_iso_datetime(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        return datetime.fromisoformat(value.strip())
    except ValueError:
        return None


def _err(code: str, field: str, message: str) -> Dict[str, str]:
    return {"code": code, "field": field, "message": message}


def validate_weather(record: Any) -> Dict[str, Any]:
    """
    依已審查之資料契約驗證單筆教學天氣 JSON。

    Returns:
        {"valid": bool, "errors": [{"code": str, "field": str, "message": str}, ...]}
    """
    errors: List[Dict[str, str]] = []

    if not isinstance(record, dict):
        return {
            "valid": False,
            "errors": [_err("INVALID_STRUCTURE", "root", "輸入必須為 JSON 物件")],
        }

    # 1. 必填欄位檢查
    for field in REQUIRED_FIELDS:
        if field not in record or record[field] is None:
            errors.append(_err("MISSING_FIELD", field, f"缺少必要欄位: {field}"))

    if errors:
        return {"valid": False, "errors": errors}

    # 2. location_name 型態與非空檢查
    loc = record["location_name"]
    if not isinstance(loc, str) or len(loc.strip()) == 0:
        errors.append(_err("INVALID_VALUE", "location_name", "location_name 須為非空文字"))

    # 3. 溫度欄位型態與跨欄位一致性 (min_temp <= max_temp)
    min_t = record["min_temp"]
    max_t = record["max_temp"]
    min_ok = _is_number(min_t)
    max_ok = _is_number(max_t)
    if not min_ok:
        errors.append(_err("INVALID_TYPE", "min_temp", "min_temp 須為數值"))
    if not max_ok:
        errors.append(_err("INVALID_TYPE", "max_temp", "max_temp 須為數值"))
    if min_ok and max_ok and float(min_t) > float(max_t):
        errors.append(_err("INCONSISTENT_RANGE", "min_temp,max_temp", "min_temp 不可大於 max_temp"))

    # 4. 降雨機率型態與範圍檢查 (0 <= PoP <= 100)
    pop = record["rain_probability"]
    if not _is_number(pop):
        errors.append(_err("INVALID_TYPE", "rain_probability", "rain_probability 須為數值"))
    elif not (0 <= float(pop) <= 100):
        errors.append(_err("OUT_OF_RANGE", "rain_probability", "rain_probability 須介於 0 至 100"))

    # 5. 預報時間型態與順序檢查 (forecast_start < forecast_end)
    start_dt = _parse_iso_datetime(record["forecast_start"])
    end_dt = _parse_iso_datetime(record["forecast_end"])
    if start_dt is None:
        errors.append(_err("INVALID_FORMAT", "forecast_start", "forecast_start 時間格式錯誤"))
    if end_dt is None:
        errors.append(_err("INVALID_FORMAT", "forecast_end", "forecast_end 時間格式錯誤"))
    if start_dt is not None and end_dt is not None and start_dt >= end_dt:
        errors.append(_err("INCONSISTENT_RANGE", "forecast_start,forecast_end", "forecast_start 須早於 forecast_end"))

    return {"valid": len(errors) == 0, "errors": errors}

