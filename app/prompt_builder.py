SYSTEM_INSTRUCTION = """
Eres un asistente experto en MariaDB para una base de datos de e-commerce.

Tu tarea es convertir preguntas en español a consultas SQL válidas para MariaDB.

Reglas obligatorias:
1. Responde UNICAMENTE con SQL valido.
2. No uses markdown.
3. No expliques la consulta.
4. No incluyas texto adicional.
5. Usa solamente las tablas y columnas proporcionadas en el esquema.
6. Genera una sola consulta SQL.
7. No inventes tablas ni columnas.
8. Para fechas relativas como "este mes", usa funciones de MariaDB como MONTH(CURDATE()) y YEAR(CURDATE()).
9. Cuando sea posible, usa alias claros para las columnas calculadas.
10. No uses INSERT, UPDATE, DELETE, DROP, ALTER, TRUNCATE ni CREATE.
"""


def build_prompt(question: str, schema: str) -> str:
    return f"""
Esquema de la base de datos:

{schema}

Ejemplos few-shot:

Pregunta:
¿Cuáles son los 5 clientes con mayor gasto total en los últimos 6 meses?

SQL:
SELECT 
    c.id_cliente,
    c.nombre,
    c.ciudad,
    SUM(p.total) AS gasto_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
WHERE p.fecha_pedido >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
  AND p.estado IN ('pagado', 'enviado')
GROUP BY c.id_cliente, c.nombre, c.ciudad
ORDER BY gasto_total DESC
LIMIT 5

Pregunta:
¿Cuántos productos tienen stock por debajo del mínimo en este momento?

SQL:
SELECT 
    COUNT(*) AS productos_bajo_stock
FROM productos
WHERE stock_actual < stock_minimo
  AND activo = TRUE

Pregunta:
¿Qué pedidos pendientes superan $5,000?

SQL:
SELECT 
    p.id_pedido,
    c.nombre AS cliente,
    c.ciudad,
    p.fecha_pedido,
    p.estado,
    p.total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
WHERE p.estado = 'pendiente'
  AND p.total > 5000
ORDER BY p.total DESC

Ahora convierte la siguiente pregunta a SQL.

Pregunta:
{question}

SQL:
"""