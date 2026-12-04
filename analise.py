import sqlite3

def ultimo_valor(conexao: sqlite3.Connection, codigo: int) -> tuple | None:
    cursor = conexao.execute("SELECT data, valor FROM indicadores WHERE codigo = ? ORDER BY data DESC LIMIT 1", (codigo,))
    return cursor.fetchone()

def media_mensal(conexao: sqlite3.Connection, codigo: int) -> list[tuple]:
    cursor = conexao.execute(
        """SELECT substr(data, 1, 7) AS mes, AVG(valor) AS media
        FROM indicadores 
        WHERE codigo = ?
        GROUP BY mes 
        ORDER BY mes""", (codigo,))
    return cursor.fetchall()

def ipca_acumulado_12m(conexao: sqlite3.Connection) -> float:
    cursor = conexao.execute("SELECT valor FROM indicadores WHERE codigo = 433 ORDER BY data DESC LIMIT 12")
    acumulado = 1
    for (valor,) in cursor.fetchall():
        acumulado *= 1 + valor / 100

    return (acumulado - 1) * 100