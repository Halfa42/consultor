import mysql.connector
from mysql.connector import Error

from app.config import settings


def get_connection():
    try:
        connection = mysql.connector.connect(
            host=settings.DB_HOST,
            port=settings.DB_PORT,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD,
            database=settings.DB_NAME,
        )

        return connection

    except Error as error:
        raise RuntimeError(f"Error al conectar con MySQL: {error}") from error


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
        raise RuntimeError(f"Error al ejecutar SQL: {error}") from error

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()