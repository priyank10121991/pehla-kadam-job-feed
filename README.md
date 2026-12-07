# Pehla Kadam Job Feed API

A small Python API over 325 fictional job posts. The backend provides a fresher feed, city normalization, duplicate removal, title search, and newest-first ordering.

## Setup

```bash
python -m pip install -r requirements.txt
pytest -q
```

## Run the API

```bash
uvicorn app:app --reload
```

Example requests:

- `GET http://127.0.0.1:8000/jobs`
- `GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst`
- `GET http://127.0.0.1:8000/jobs?city=Bangalore&fresher_only=false`
- `GET http://127.0.0.1:8000/health`

Interactive API documentation is available at `/docs` while the server is running.
