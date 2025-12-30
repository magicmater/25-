import importlib


def test_year_ganji_known():
    m = importlib.import_module("utils.manse_ryeok")
    assert m.year_ganji(1984) == "甲子"
    assert m.year_ganji(2024) == "甲辰"


def test_to_ganji_string_parsing():
    m = importlib.import_module("utils.manse_ryeok")
    res = m.to_ganji("甲子 乙丑 丙寅 丁卯")
    assert res["year"] == "甲子"
    assert res["month"] == "乙丑"
    assert res["day"] == "丙寅"
    assert res["hour"] == "丁卯"


def test_to_ganji_year_only():
    m = importlib.import_module("utils.manse_ryeok")
    res = m.to_ganji(1990)
    assert res["year"] == "庚午"  # 1990 corresponds to 庚午 by the 60-year cycle
    assert res["month"] == "??"
