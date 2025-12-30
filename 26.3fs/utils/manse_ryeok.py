"""Minimal 만세력 helper utilities.

This module provides a safe, conservative utility for producing the 천간/지지 (간지) for
the year (based on the Gregorian year) and a light wrapper for assembling an 8-character
result when a full lunar calendar conversion is not available.

Notes:
- Full, accurate month/day/hour 간지 requires lunar-calendar calculations and timezone/locale
  handling (윤달, 음/양력). For production use, integrate a tested library or authoritative API.
- This module intentionally returns '??' placeholders for month/day/hour when exact conversion
  is not possible, and documents that the output may be approximate.
"""
from __future__ import annotations

HEAVENLY_STEMS = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
EARTHLY_BRANCHES = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]


def year_ganji(year: int) -> str:
    """Return the 간지 (천간+지지) for a Gregorian `year`.

    This uses the well-known 60-year cycle with 1984 == 甲子 as the base.
    The result is suitable as an approximate year pillar.
    """
    cycle = (year - 1984) % 60
    stem = HEAVENLY_STEMS[cycle % 10]
    branch = EARTHLY_BRANCHES[cycle % 12]
    return f"{stem}{branch}"


def to_ganji_from_year_only(year: int) -> dict:
    """Return a dict representing a best-effort four-pillars where only the year is accurate.

    Keys: `year`, `month`, `day`, `hour` where year is computed and others are '??'.
    Use this only when accurate lunar conversion isn't available; prefer `to_ganji()` when
    integrating a proper calendar library.
    """
    return {
        "year": year_ganji(year),
        "month": "??",
        "day": "??",
        "hour": "??",
    }


def to_ganji(input_value) -> dict:
    """Return an 4-pillars-like dict for `input_value`.

    Supported inputs:
    - If `input_value` is a string containing two-character 간지 blocks (example: '甲子 乙丑 丙寅 丁卯'),
      returns parsed values (best-effort).
    - If `input_value` is an `int` (year) or contains an attribute `year` (e.g., `datetime`), returns
      a year-only best-effort result (other pillars '??').

    The function is intentionally conservative and does not attempt lunar conversion.
    """
    if isinstance(input_value, str):
        parts = [p.strip() for p in input_value.split() if p.strip()]
        # Expecting up to 4 items (year, month, day, hour)
        result = {"year": "??", "month": "??", "day": "??", "hour": "??"}
        if len(parts) >= 1:
            result["year"] = parts[0]
        if len(parts) >= 2:
            result["month"] = parts[1]
        if len(parts) >= 3:
            result["day"] = parts[2]
        if len(parts) >= 4:
            result["hour"] = parts[3]
        return result

    # datetime-like objects (duck-typing)
    year = None
    try:
        year = int(input_value)
    except Exception:
        try:
            year = int(getattr(input_value, "year", None))
        except Exception:
            year = None

    if year is not None:
        return to_ganji_from_year_only(year)

    raise TypeError("Unsupported input for to_ganji; provide year(int), datetime-like, or ganji string")


if __name__ == "__main__":
    # quick manual demo
    print("1984 ->", year_ganji(1984))
    print("2024 ->", year_ganji(2024))
    print("from string ->", to_ganji('甲子 乙丑 丙寅 丁卯'))
