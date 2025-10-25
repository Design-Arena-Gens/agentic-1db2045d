# JEWELIA API

Production-ready FastAPI backend for a marketplace of Indian local jewellery shops with AR-ready product metadata.

## Features
- JWT authentication, roles: customer, shop_owner, admin
- Entities: users, cities, shops, products, favorites, inquiries
- City/state filtering, category search, text search
- OpenAPI docs at `/docs`
- Alembic migrations and seed data
- Dockerfile and Kubernetes manifests
- Vercel serverless entry (Python runtime)

## Quickstart (local)
1. Python 3.11
2. Create venv and install deps:
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```
3. Run migrations and seed:
```bash
alembic upgrade head
python seed/seed_data.py
```
4. Run server:
```bash
uvicorn src.main:app --reload
```

## Environment
- `DATABASE_URL` (e.g., `postgresql+psycopg2://user:pass@host:5432/db`)
- `SECRET_KEY` (fallback to default dev key)

## Docker
```bash
docker build -t jewelia-api .
docker run -p 8000:8000 -e DATABASE_URL=sqlite:///./app.sqlite jewelia-api
```

## Kubernetes
- Update `k8s/deployment.yaml` image
- Create secret `jewelia-secrets` with `DATABASE_URL`, `SECRET_KEY`
- Apply manifests

## Authentication
- Register: `POST /auth/register`
- Login: `POST /auth/login` (OAuth2 password flow) -> `access_token`
- Use header `Authorization: Bearer <token>`

## Notes
- For AR try-at-home, serve `ar_model_url` GLB/USDZ via CDN; frontends can integrate WebXR/8th Wall. WhatsApp deep links can be created from `whatsapp` fields of shops.
