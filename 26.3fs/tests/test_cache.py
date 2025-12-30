import importlib
import time


def test_cache_save_and_get():
    mod = importlib.import_module("services.cache")
    db = mod.CacheDB(":memory:")
    try:
        db.save("user1", "hello", "resp1")
        res = db.get_cached_response("user1", "hello", within_hours=24)
        assert res == "resp1"
    finally:
        db.close()


def test_cache_within_hours():
    mod = importlib.import_module("services.cache")
    db = mod.CacheDB(":memory:")
    try:
        old_ts = int(time.time()) - 25 * 3600
        db.save("u2", "oldmsg", "oldresp", created_at=old_ts)
        assert db.get_cached_response("u2", "oldmsg", within_hours=24) is None
        # but if we increase window, it should return
        assert db.get_cached_response("u2", "oldmsg", within_hours=26) == "oldresp"
    finally:
        db.close()
