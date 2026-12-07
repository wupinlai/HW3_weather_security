#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
離線教學驗證腳本：僅讀取 synthetic_weather_sample.json，
驗證欄位型態與前端 JSON 結構，並寫入獨立的 teaching_weather.db。
不讀取任何真實金鑰、不連線外部服務、不改動 Lesson-2 原始專案。
"""

import json
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLE_JSON_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "synthetic_weather_sample.json"))
TEACHING_DB_PATH = os.path.join(BASE_DIR, "teaching_weather.db")


def validate_sample(payload: dict) -> dict:
    """驗證教學 JSON 樣本的資料表欄位型態與前端匯出結構。"""
    db_rec = payload["db_record"]
    assert isinstance(db_rec["id"], int), "id 必須為 int"
    assert isinstance(db_rec["region_name"], str) and db_rec["region_name"], "region_name 必須為非空 str"
    assert isinstance(db_rec["start_time"], str) and db_rec["start_time"], "start_time 必須為非空 str"
    assert isinstance(db_rec["end_time"], str) and db_rec["end_time"], "end_time 必須為非空 str"
    assert isinstance(db_rec["min_t"], (int, float)), "min_t 必須為數值"
    assert isinstance(db_rec["max_t"], (int, float)), "max_t 必須為數值"
    assert db_rec["min_t"] <= db_rec["max_t"], "min_t 不可大於 max_t"
    assert isinstance(db_rec["pop"], int) and 0 <= db_rec["pop"] <= 100, "pop 必須為 0~100 的 int"
    assert isinstance(db_rec["wx"], str), "wx 必須為 str"
    assert isinstance(db_rec["ci"], str), "ci 必須為 str"

    fe = payload["frontend_export_sample"]
    for key in ("metadata", "warnings", "data"):
        assert key in fe, f"frontend_export_sample 缺少 {key}"
    assert len(fe["data"]) == 1 and fe["data"][0]["county"] == db_rec["region_name"]
    return db_rec


def init_and_load_teaching_db(db_path: str, db_rec: dict) -> tuple:
    """建立獨立教學資料庫並以參數化查詢寫入、讀回驗證。"""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS TemperatureForecasts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                region_name TEXT NOT NULL,
                start_time TEXT NOT NULL,
                end_time TEXT NOT NULL,
                min_t REAL,
                max_t REAL,
                pop INTEGER,
                wx TEXT,
                ci TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        cursor.execute(
            """
            INSERT OR REPLACE INTO TemperatureForecasts (
                id, region_name, start_time, end_time, min_t, max_t, pop, wx, ci, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                db_rec["id"],
                db_rec["region_name"],
                db_rec["start_time"],
                db_rec["end_time"],
                db_rec["min_t"],
                db_rec["max_t"],
                db_rec["pop"],
                db_rec["wx"],
                db_rec["ci"],
                db_rec["created_at"],
            ),
        )
        conn.commit()

        cursor.execute(
            "SELECT id, region_name, start_time, end_time, min_t, max_t, pop, wx, ci, created_at "
            "FROM TemperatureForecasts WHERE id = ?",
            (db_rec["id"],),
        )
        row = cursor.fetchone()
        return row
    finally:
        conn.close()


def main():
    with open(SAMPLE_JSON_PATH, "r", encoding="utf-8") as f:
        payload = json.load(f)

    db_rec = validate_sample(payload)
    print("[OK] 教學樣本欄位型態與前端 JSON 結構驗證通過。")

    row = init_and_load_teaching_db(TEACHING_DB_PATH, db_rec)
    print(f"[OK] 已寫入獨立教學資料庫: {TEACHING_DB_PATH}")
    print(f"[OK] 查詢讀回紀錄: {row}")


if __name__ == "__main__":
    main()

