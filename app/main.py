from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Привіт! API працює в Docker Compose!"}

@app.get("/db-check")
def check_db():
    try:
        # Намагаємось підключитися до бази даних
        conn = psycopg2.connect(
            host=os.environ.get("DB_HOST", "db"), # ім'я сервісу БД у docker-compose
            database=os.environ.get("POSTGRES_DB", "mydatabase"),
            user=os.environ.get("POSTGRES_USER", "myuser"),
            password=os.environ.get("POSTGRES_PASSWORD", "mypassword")
        )
        conn.close()
        return {"status": "success", "message": "Підключення до Бази Даних успішне!"}
    except Exception as e:
        return {"status": "error", "message": f"Помилка підключення: {str(e)}"}