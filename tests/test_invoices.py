def test_invoice_total_matches_lines(db):
    cursor = db.execute("""
        SELECT i.InvoiceId, i.Total, SUM(il.UnitPrice * il.Quantity) AS LinesTotal
        FROM Invoice i
        JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
        GROUP BY i.InvoiceId
        HAVING ROUND(i.Total, 2) != ROUND(LinesTotal, 2);
    """)
    rows = cursor.fetchall()
    assert len(rows) == 0

def test_no_invoice_from_future(db):
    cursor = db.execute("""
        SELECT COUNT(*) 
        FROM Invoice
        WHERE DATE(InvoiceDate) > DATE('now')
    """)
    count = cursor.fetchone()[0]
    assert count == 0