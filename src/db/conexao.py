import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()


def conectar():
    """Abre uma conexão com o PostgreSQL usando os dados do arquivo .env."""
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "contaclara"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD"),
        options="-c search_path=contaclara",
    )