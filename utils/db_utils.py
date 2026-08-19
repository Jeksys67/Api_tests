import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_university_connection():
    return psycopg.connect(
        host="localhost",
        port=5431,
        dbname=os.getenv("POSTGRES_DB_UNIVERSITY"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),)


def clear_university_db():
    with get_university_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                TRUNCATE TABLE
                    grades,
                    students,
                    teachers,
                    groups
                RESTART IDENTITY CASCADE;
            """)