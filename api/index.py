from fastapi import FastAPI
from src.main import app as fastapi_app

# Vercel expects an entrypoint-level variable named `app`
app = fastapi_app
