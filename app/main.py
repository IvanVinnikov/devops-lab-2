from fastapi import FastAPI
import psycopg2
import os
import datetime

app = FastAPI()

# Створюємо директорію для логів
os.makedirs("/app/logs", exist_ok=True)
LOG_FILE = "/app/logs/app.log"

def write_log(message):
    """Функція для запису логів у файл"""
    with open(LOG_FILE, "a") as f:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {message}\n")

@app.get("/")
def read_root():
    write_log("Accessed root endpoint")
    return {"message": "Привіт! API працює в Kubernetes!"}

@app.get("/db-check")
def check_db():
    try:
        conn = psycopg2.connect(
            host=os.environ.get("DB_HOST", "db"),
            database=os.environ.get("POSTGRES_DB", "mydatabase"),
            user=os.environ.get("POSTGRES_USER", "myuser"),
            password=os.environ.get("POSTGRES_PASSWORD", "mypassword")
        )
        conn.close()
        write_log("Database connection successful")
        return {"status": "success", "message": "Підключення до Бази даних успішне!"}
    except Exception as e:
        write_log(f"Database connection failed: {str(e)}")
        return {"status": "error", "message": f"Помилка підключення: {str(e)}"}