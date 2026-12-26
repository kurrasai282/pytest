# Practice exercises

Work in order; write tests for edge cases, then implement. Do not look for a complete answer key: these are deliberately unsolved.

## 1. Shared package + Calculator
- Add `power(x, y)` in `backend_toolkit/calculator.py` and export it from `backend_toolkit/__init__.py`.
- Extend Calculator's schema and service so `POST /calculate` accepts `{"operation":"power","x":2,"y":3}` and returns `{"operation":"power","result":8}`.
- Run the calculator starter tests and `practice_checks.py`. Add your own power tests, including exponent zero.

## 2. Users
- Add `GET /users/{user_id}`. Return the saved user for an existing ID or HTTP 404 with `{"detail":"User not found"}`.
- Add a test for an unknown ID. Hint: use the repository rather than storing another copy in the route.

## 3. Products
- Add optional query parameters `skip` (default 0, minimum 0) and `limit` (default 10, minimum 1, maximum 100) to `GET /products`. Return the slice `products[skip:skip + limit]` in insertion order. Invalid values should return 422.
- Add tests for the defaults and invalid values.

## 4. Monitoring
- Add `GET /summary` returning `{"total": N, "online": N, "offline": N}` based on checks created by `POST /check`. Counts start at zero and reflect every check, including repeated names.
- Add tests for an empty list and mixed states. This is simulated monitoring only; do not add real network scans.

## 5. Gateway
- Add `GET /products-count` which calls Products `GET /products` at `http://127.0.0.1:8003`, then returns `{"count": N}`. For this exercise count the items returned by that endpoint (which defaults to at most 10), not all stored products. Set a timeout and map downstream failures to HTTP 502 like `/users-count`.
- Mock the HTTP client in tests; do not require a running server for automated tests. Think about why a production count needs a dedicated endpoint or pagination.

## Bonus (no provided checks)
- Prevent duplicate user emails, case-insensitively; define a useful error response and test it.
- Add unit tests for normalization and arithmetic directly in the shared package.
- Let the gateway URLs and timeout be configured via environment variables; test invalid configuration.
- Replace the in-memory product repository with SQLite behind the same interface. Write integration tests with a temporary database.
