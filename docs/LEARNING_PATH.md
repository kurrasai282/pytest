# Learning path

1. Read the root README and set up the apps. Run each starter test suite.
2. Open `shared_package/pyproject.toml`. Trace `backend_toolkit/__init__.py` to the individual modules. Change code in the shared package and see how editable installation makes it available to each app.
3. Trace `app/main.py` → `app/routes.py` → `app/service.py`. The Users and Products services also use `repository.py`; schemas describe request and response data.
4. Try each API using `/docs` or the examples below.
5. Work through `EXERCISES.md`. Run starter tests after each change and run the exercise checks explicitly. The checks initially fail by design.
6. Explain why each app runs in its own environment and why changing an in-memory store in one process does not affect another.

## Sample requests (bash)

```bash
curl -X POST http://127.0.0.1:8001/users -H 'Content-Type: application/json' -d '{"name":"Asha","email":"asha@example.com"}'
curl http://127.0.0.1:8001/users
curl -X POST http://127.0.0.1:8002/calculate -H 'Content-Type: application/json' -d '{"operation":"add","x":4,"y":3}'
curl -X POST http://127.0.0.1:8003/products -H 'Content-Type: application/json' -d '{"name":"Keyboard","price":1200}'
curl -X POST http://127.0.0.1:8004/check -H 'Content-Type: application/json' -d '{"name":"demo","online":true}'
curl http://127.0.0.1:8005/users-count
```

PowerShell users can use the Swagger pages or `curl.exe` with PowerShell-compatible quoting. Gateway needs the Users app running. Each app has a `/health` endpoint.
