import pytest

def test_tracks_exist(db):
    cursor = db.execute("SELECT COUNT(*) FROM Track")
    count = cursor.fetchone()[0]
    assert count > 0

def test_no_tracks_with_invalid_price(db):
    cursor = db.execute("SELECT COUNT(*) FROM Track WHERE UnitPrice <= 0")
    count = cursor.fetchone()[0]
    assert count == 0