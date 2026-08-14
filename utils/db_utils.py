import psycopg


def get_university_connection():
    return psycopg.connect(
        host="localhost",
        port=5431,
        dbname="university",
        user="postgres",
        password="1234"
    )


def get_all_grades() -> list[int]:
    with get_university_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT grade FROM grades")
            rows = cursor.fetchall()

    return [row[0] for row in rows]
