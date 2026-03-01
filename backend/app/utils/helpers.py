from datetime import datetime
from typing import Any, Dict


def format_response(code: int = 200, message: str = "成功", data: Any = None) -> Dict:
    return {
        "code": code,
        "message": message,
        "data": data
    }


def format_list_response(code: int = 200, message: str = "成功", rows: list = None, total: int = 0) -> Dict:
    return {
        "code": code,
        "message": message,
        "rows": rows or [],
        "total": total
    }


def datetime_to_str(dt: datetime, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    if dt:
        return dt.strftime(fmt)
    return None
