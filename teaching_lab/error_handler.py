#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lab 13 教學實作：雙軌安全錯誤處理與日誌遮罩模組（離線純函式，非正式服務）。
區分「公開回應（最小揭露）」與「內部紀錄（可追溯、遮罩秘密）」。
"""

from datetime import datetime, timezone
import re
from typing import Any, Dict, Tuple

AUTH_PARAM_RE = re.compile(r"([?&]Authorization=)[^&\s]+", re.IGNORECASE)


def redact_sensitive(text: str) -> str:
    """遮罩 URL 中的 Authorization 等敏感參數，避免寫入內部日誌。"""
    return AUTH_PARAM_RE.sub(r"\1***", text)


def handle_error(
    category: str,
    *,
    event_id: str,
    req_id: str = "",
    field: str = "",
    detail: str = "",
) -> Tuple[int, Dict[str, Any], Dict[str, Any]]:
    """
    依 error-contract.md 雙軌規格產生 (http_status, public_response, internal_log)。
    """
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    safe_detail = redact_sensitive(detail) if detail else ""

    if category == "INVALID_TYPE":
        status = 400
        public = {
            "error_code": "INVALID_TYPE",
            "message": "格式不符",
            "event_id": event_id,
            "action_hint": "請確認數值欄位型態後重試",
        }
        internal = {
            "timestamp": timestamp,
            "event_id": event_id,
            "event_category": "VALIDATION_ERROR",
            "requirement_id": req_id or "R02",
            "field": field,
            "outcome": "REJECTED",
        }
    elif category == "MISSING_FIELD":
        status = 400
        public = {
            "error_code": "MISSING_FIELD",
            "message": "資料不完整",
            "event_id": event_id,
            "action_hint": "請補齊必要欄位後重試",
        }
        internal = {
            "timestamp": timestamp,
            "event_id": event_id,
            "event_category": "VALIDATION_ERROR",
            "requirement_id": req_id or "R01",
            "field": field,
            "outcome": "REJECTED",
        }
    elif category == "SERVICE_UNAVAILABLE":
        status = 503
        public = {
            "error_code": "SERVICE_UNAVAILABLE",
            "message": "稍後再試",
            "event_id": event_id,
            "action_hint": "系統暫時忙碌，請稍後再試",
        }
        internal = {
            "timestamp": timestamp,
            "event_id": event_id,
            "event_category": "UPSTREAM_TIMEOUT",
            "outcome": "FALLBACK_MOCK",
            "detail": safe_detail,
        }
    else:
        status = 500
        public = {
            "error_code": "INTERNAL_ERROR",
            "message": "處理失敗",
            "event_id": event_id,
            "action_hint": "請提供事件編號聯繫管理員",
        }
        internal = {
            "timestamp": timestamp,
            "event_id": event_id,
            "event_category": "UNHANDLED_EXCEPTION",
            "outcome": "FAILED",
        }

    return status, public, internal

