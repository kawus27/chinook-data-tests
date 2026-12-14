import pytest

@pytest.mark.parametrize("child_table, parent_table, key_column", [
    pytest.param("Invoice", "Customer", "CustomerId", id = "invoice_has_customer"),
    pytest.param("InvoiceLine", "Track", "TrackId", id = "InvoiceLine_has_Track"),
    pytest.param("Track", "Album", "AlbumId", id = "Track_has_album")
])
def test_no_orphans(db, child_table, parent_table, key_column):
    cursor = db.execute(f"""
    SELECT COUNT(*)
    FROM {child_table}
    LEFT JOIN {parent_table} ON {child_table}.{key_column} = {parent_table}.{key_column}
    WHERE {parent_table}.{key_column} IS NULL
    """)
    count = cursor.fetchone()[0]
    assert count == 0