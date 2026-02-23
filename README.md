# WebServerTest

A small Flask web server listening on **port 101010** with:

- Modern login page (`admin` / `admin`)
- Post-login page with **Great** and **Retry** buttons
- **Great** shows a dancing monkey
- **Retry** logs out and returns to login
- Pytest test suite

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open: `http://localhost:101010`

## Test

```bash
source .venv/bin/activate
pytest -q
```
