from app.config import validate_settings
from app.database import execute_query
from app.llm_client import translate
from app.utils import read_file, format_table


SCHEMA_PATH = "database/schema.sql"


def print_header():
    print("=" * 70)
    print("ASISTENTE CONVERSACIONAL DE BASE DE DATOS CON IA")
    print("=" * 70)
    print("Escribe una pregunta en español sobre la base de datos.")
    print("Ejemplo: ¿Cuáles son los 5 productos más vendidos este mes?")
    print("Escribe 'salir' para terminar.")
    print("=" * 70)


def main():
    validate_settings()

    schema = read_file(SCHEMA_PATH)

    print_header()

    while True:
        question = input("\n¿Que quieres saber sobre el negocio? ").strip()

        if question.lower() in ["salir", "exit", "quit"]:
            print("\nPrograma finalizado.")
            break

        if not question:
            print("Escribe una pregunta valida.")
            continue

        try:
            sql = translate(question, schema)

            print("\nSQL generado:")
            print("-" * 70)
            print(sql)
            print("-" * 70)

            columns, rows = execute_query(sql)

            print("\nResultados:")
            print(format_table(columns, rows))

        except Exception as error:
            print("\nOcurrio un error:")
            print(error)


if __name__ == "__main__":
    main()