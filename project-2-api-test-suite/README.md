# API Test Suite

Pytest-based API test suite against [reqres.in](https://reqres.in), covering CRUD operations, authentication, schema validation, and negative/boundary cases on a REST API.

![CI](https://github.com/kavinraa/sdet-portfolio/actions/workflows/tests.yml/badge.svg)

## What this covers
- **CRUD:** create, read, update, delete users — including negative cases (invalid ID, empty payload, wrong data type)
- **Auth:** token-based login flow, module-scoped fixture reuse to avoid redundant auth calls
- **Schema validation:** response shape asserted against expected structure
- **Parametrized testing:** one test definition covering multiple input cases
- **Builder pattern:** `builders.py` — fluent, chainable test-data construction (`UserDataBuilder().with_name(...).with_job(...).build()`) instead of hardcoded payload dicts
- **Config-driven environment:** `config.py` reads `API_BASE_URL`, `API_TIMEOUT`, `REQRES_API_KEY` from environment variables — no hardcoded URLs or secrets

## Architecture
- `api_client.py` — thin API client wrapping `requests` calls behind named methods (`get_user`, `create_user`, etc.) so tests never touch raw HTTP calls directly
- `conftest.py` — shared fixtures (`client`, `auth_token`, `auth_headers`), scoped appropriately (function vs module) to avoid redundant setup
- `builders.py` — test-data builder for flexible, readable payload construction
- `tests/` — one file per resource/concern

## Running locally
```bash
pip install -r requirements.txt
export REQRES_API_KEY=your_key_here   # or $env:REQRES_API_KEY= on PowerShell
pytest -v
```

## CI
Runs automatically on every push via GitHub Actions (`.github/workflows/tests.yml`), using a repo secret for the API key.

## A real finding, not just a feature list
reqres.in has no persistence layer — `PUT` on a non-existent user ID returns `200`, not `404`, and deleting the same user twice returns `204` both times instead of `410 Gone`. Both are documented in-test rather than assumed away, since a real API with actual state would behave differently — worth knowing the difference between "textbook expected" and "what the system under test actually does."