#!/bin/bash

poetry run alembic upgrade head
poetry run uvicorn app.main:app --host 0.0.0.0 --reload --port 8000 --log-level debug
