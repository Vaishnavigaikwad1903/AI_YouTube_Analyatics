from sqlalchemy import create_engine, text
import urllib.parse
import os
from dotenv import load_dotenv

load_dotenv()

# ---------------- DATABASE CONFIG ----------------
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "Vaishnavi@1903")
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_NAME = os.getenv("DB_NAME", "YouTube_analysis")

# ---------------- CREATE ENGINE ----------------
def get_engine():
    try:

        password = urllib.parse.quote_plus(DB_PASSWORD)

        connection_string = (
            f"mysql+pymysql://{DB_USER}:{password}"
            f"@{DB_HOST}:3306/{DB_NAME}"
        )

        engine = create_engine(
            connection_string,
            pool_pre_ping=True
        )

        # Test Connection
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        print("✅ MySQL Connected Successfully")
        return engine

    except Exception as e:
        print("❌ Database Connection Error:", e)
        return None


# ---------------- MAIN ----------------
engine = get_engine()