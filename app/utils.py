from pathlib import Path
from tabulate import tabulate


def read_file(path: str) -> str:
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"No se encontro el archivo: {path}")

    return file_path.read_text(encoding="utf-8")


def clean_sql_response(text: str) -> str:
    sql = text.strip()

    sql = sql.replace("```sql", "")
    sql = sql.replace("```SQL", "")
    sql = sql.replace("```", "")
    sql = sql.strip()

    if sql.endswith(";"):
        sql = sql[:-1].strip()

    return sql


def format_table(columns, rows):
    if not rows:
        return "La consulta no devolvio resultados."

    table_data = []

    for row in rows:
        table_data.append([row.get(column) for column in columns])

    return tabulate(table_data, headers=columns, tablefmt="grid")