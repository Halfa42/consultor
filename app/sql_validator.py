import re


FORBIDDEN_KEYWORDS = [
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "CREATE",
    "REPLACE",
    "GRANT",
    "REVOKE",
]


def validate_select_only(sql: str) -> None:
    """
    Permite únicamente consultas SELECT.
    """

    normalized = sql.strip().upper()

    if not normalized.startswith("SELECT"):
        raise ValueError(
            "Solo se permiten consultas SELECT."
        )

    for keyword in FORBIDDEN_KEYWORDS:
        pattern = rf"\b{keyword}\b"

        if re.search(pattern, normalized):
            raise ValueError(
                f"Consulta bloqueada. Contiene palabra prohibida: {keyword}"
            )