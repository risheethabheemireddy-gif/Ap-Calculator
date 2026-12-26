# AP Sum Calculator (Client–Server)

## Aim
Build a client–server application that computes the sum of an Arithmetic Progression and stores each calculation.

## Problem statement
Given the number of terms n, first term a and last term l, compute S = n(a + l) / 2.

## Architecture
```
+----------------------+  HTTP/JSON  +---------------------+    SQL    +------------------+
| Client (browser)     | ----------> | Server (Flask)      | --------> | SQLite (ap.db)   |
| HTML, CSS, JS        | <---------- | validate, compute   | <-------- | ap_calculations  |
+----------------------+             +---------------------+           +------------------+
```

| Method | URL | Purpose | Status codes |
|---|---|---|---|
| POST | /api/calculate | Body `{"n":10,"a":1,"l":10}` | 201, 400, 500 |
| GET | /api/history | Latest 50 records | 200, 500 |

## Database schema
A single entity, so there are no relationships. It is in third normal form apart from `ap_sum`,
which is derived from the other columns and stored on purpose as the calculation record.

| Column | Type | Constraint |
|---|---|---|
| id | INTEGER | Primary key, auto-increment |
| num_terms | INTEGER | Not null, greater than 0 |
| first_term | DOUBLE | Not null |
| last_term | DOUBLE | Not null |
| ap_sum | DOUBLE | Not null |
| created_at | TIMESTAMP | Default current time (UTC) |

## Setup and run (Python 3.9+)
1. Open a terminal in the project folder.
2. `python -m venv venv`
3. Windows: `venv\Scripts\activate`. Linux/macOS: `source venv/bin/activate`
4. `pip install -r server/requirements.txt`
5. `python server/app.py`
6. Open http://127.0.0.1:5000 (do not open index.html directly).

The database file is created automatically from `database/schema.sql`.

## Test cases
| n | a | l | Expected |
|---|---|---|---|
| 10 | 1 | 10 | 55 |
| 5 | -10 | -2 | -30 |
| 4 | 1.5 | 6 | 15 |
| 3 | -5 | 5 | 0 |
| 1 | 7 | 7 | 7 |
| 0 | 1 | 2 | Error: n must be positive |
| 2.5 | 1 | 2 | Error: n must be whole |
| 5 | (blank) | 2 | Error: enter valid numbers |
| 1 | 2 | 9 | Error: one term needs a = l |

## Assumptions
n is at most 1,000,000,000 and terms are within ±1e15. Decimals use floating-point arithmetic.

