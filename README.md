# AP Sum Calculator (Client–Server)

**Live demo:** https://ap-calculator-80l4.onrender.com

## Aim
Build a client–server application that computes the sum of an Arithmetic Progression and stores each calculation.

## Problem statement
Given the first term a, last term l and number of terms n, compute S = n(a + l) / 2.

## Architecture
```
+----------------------+  HTTP/JSON  +---------------------+    SQL    +------------------+
| Client (browser)     | ----------> | Server (Flask)      | --------> | SQLite (ap.db)   |
| HTML, CSS, JS        | <---------- | validate, compute   | <-------- | ap_calculations  |
+----------------------+             +---------------------+           +------------------+
```

| Method | URL | Purpose | Status codes |
|---|---|---|---|
| POST | /api/calculate | Body `{"n":5,"a":1,"l":5}` | 201, 400, 500 |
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
| created_at | TIMESTAMP | Not null, default current time (UTC) |

## Setup and run (Python 3.9+)
1. Open a terminal in the project folder.
2. `python -m venv venv`
3. Windows: `venv\Scripts\activate`. Linux/macOS: `source venv/bin/activate`
4. `pip install -r server/requirements.txt`
5. `python server/app.py`
6. Open http://127.0.0.1:5000 (do not open index.html directly).

The database file is created automatically from `database/schema.sql`.

## Deployment (Render)
- Build command: `pip install -r server/requirements.txt gunicorn`
- Start command: `gunicorn --chdir server app:app`

On the free plan, history is cleared when the service restarts or redeploys.

## Test cases
| a | l | n | Expected |
|---|---|---|---|
| 1 | 5 | 5 | 15 |
| 1 | 10 | 10 | 55 |
| -10 | -2 | 5 | -30 |
| 1.5 | 6 | 4 | 15 |
| -5 | 5 | 3 | 0 |
| 7 | 7 | 1 | 7 |
| 1 | 2 | 0 | Error: n must be positive |
| 1 | 2 | 2.5 | Error: n must be whole |
| (blank) | 2 | 5 | Error: enter valid numbers |
| 2 | 9 | 1 | Error: one term needs a = l |

## Assumptions
n is at most 1,000,000,000 and terms are within ±1e15. Decimals use floating-point arithmetic.
