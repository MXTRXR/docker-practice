import os
import logging
from fastapi import FastAPI, HTTPException
import psycopg2

app = FastAPI(title="Isolated Practice API")
logger = logging.getLogger(__name__)


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "practice"),
        user=os.getenv("DB_USER", "practice"),
        password=os.getenv("DB_PASSWORD", "practice_pass"),
        connect_timeout=3,
    )


@app.get("/health")
def health():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
        return {"status": "ok", "database": "ready"}
    except Exception as error:
        logger.exception("Database health check failed")
        raise HTTPException(status_code=503, detail=str(error))


@app.get("/items")
def items():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT id, name FROM items ORDER BY id")
                rows = cursor.fetchall()
        return [{"id": row[0], "name": row[1]} for row in rows]
    except Exception as error:
        logger.exception("Items query failed")
        raise HTTPException(status_code=503, detail=str(error))
