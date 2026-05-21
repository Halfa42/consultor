import mysql.connector
from mysql.connector import Error

from app.config import settings


def get_connection():
    try:
        return mysql.connector.connect(
            host=settings.DB_HOST,
            port=settings.DB_PORT,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD,
            database=settings.DB_NAME,
        )

    except Error as error:
        raise RuntimeError(
            f"Error al conectar con MySQL: {error}"
        ) from error


def explain_query(sql: str):
    """
    Ejecuta EXPLAIN y devuelve filas estimadas.
    """

    connection = None
    cursor = None

    try:
        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        cursor.execute(f"EXPLAIN {sql}")

        plan = cursor.fetchall()

        estimated_rows = 0

        for row in plan:
            estimated_rows += int(row.get("rows", 0))

        return estimated_rows, plan

    except Error as error:
        raise RuntimeError(
            f"Error al ejecutar EXPLAIN: {error}"
        ) from error

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


def execute_query(sql: str):
    connection = None
    cursor = None

    try:
        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        cursor.execute(sql)

        rows = cursor.fetchall()

        columns = cursor.column_names

        return columns, rows

    except Error as error:
        raise RuntimeError(
            f"Error al ejecutar SQL: {error}"
        ) from error

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
            
def save_audit(
    question: str,
    sql: str,
    returned_rows: int
):
    connection = None
    cursor = None

    try:
        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO auditoria_consultas
            (
                pregunta_original,
                sql_generado,
                filas_devueltas
            )
            VALUES (%s,%s,%s)
            """,
            (
                question,
                sql,
                returned_rows
            )
        )

        connection.commit()

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()