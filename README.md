# User Profile Service

Brique isolée démontrant une architecture senior : typage strict (Pydantic v2 `extra=forbid`), séparation models/services/api, tests unitaires à 100 %.

## Lancer les tests
```bash
pip install -r requirements.txt
python -m pytest tests/ -v
```

## Lancer l’API (dev)
```bash
uvicorn app.main:app --reload
```

OpenAPI : http://127.0.0.1:8000/docs
