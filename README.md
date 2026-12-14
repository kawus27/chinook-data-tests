![Tests](https://github.com/kawus27/chinook-data-tests/actions/workflows/testy.yml/badge.svg)

# Chinook data tests

Automated data quality tests for the [Chinook](https://github.com/lerocha/chinook-database) sample database (a digital music store: customers, invoices, tracks, albums). Written in Python with pytest and the built-in `sqlite3` module, run automatically on every push with GitHub Actions.

## What is tested

| Area | What the tests check |
| --- | --- |
| Tracks | tracks exist; no track has a price of zero or less |
| Customers | no duplicate e-mail addresses; every e-mail contains `@` |
| Invoices | invoice total equals the sum of its lines (unit price × quantity); no invoice is dated in the future |
| Referential integrity | no orphaned rows: every invoice has a customer, every invoice line has a track, every track has an album (one parametrized test) |

## Notes on the approach

- **Count the bad rows, expect zero.** Most tests select the rows that break a rule and assert that there are none. Tests that return a list (duplicates, mismatched totals) show the offending rows when they fail.
- **Money is compared after rounding.** Invoice totals are compared with `ROUND(x, 2)`. Without it, floating point arithmetic (e.g. `5.94` vs `5.9399999999999995`) reports 57 false mismatches.
- **Dates are compared as dates.** `DATE(InvoiceDate) > DATE('now')` instead of comparing text, so an invoice dated today is not treated as a future one.
- **Orphans are found with `LEFT JOIN ... IS NULL`.** The parent/child pairs are parameters, so a new relation is one line.
- **Each test gets its own connection.** The `db` fixture in `conftest.py` opens the database before a test and closes it afterwards with `yield`.

## Project structure

```
├── data/
│   └── Chinook_Sqlite.sqlite   # sample database (read only)
├── conftest.py                 # db fixture
├── tests/
│   ├── test_tracks.py
│   ├── test_customers.py
│   ├── test_invoices.py
│   └── test_referential_integrity.py
└── .github/workflows/          # CI: tests run on every push
```

## How to run

```
python -m pip install -r requirements.txt
python -m pytest -v
```

## Database

The Chinook database comes from [lerocha/chinook-database](https://github.com/lerocha/chinook-database) and is distributed under its own license. The file is included unchanged in `data/`.
