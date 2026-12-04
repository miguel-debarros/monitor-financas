import sqlite3

def conectar(caminho: str = "dados.db") -> sqlite3.Connection:
    conexao = sqlite3.connect(caminho)
    return conexao

def criar_tabela(conexao: sqlite3.Connection) -> None:
    conexao.execute(
        """CREATE TABLE IF NOT EXISTS indicadores (
            codigo INTEGER,
            data TEXT,
            valor REAL,
            PRIMARY KEY(codigo, data)
        )"""
        )
    conexao.commit()

def salvar_serie(conexao: sqlite3.Connection, codigo: int, dados: list[dict]) -> None:
    for item in dados:
        conexao.execute(
            """INSERT OR IGNORE INTO indicadores (codigo, data, valor) VALUES (?, ?, ?)""", 
            (codigo, item['data'].strftime("%Y-%m-%d"), item['valor'])
        )
    conexao.commit()

def ler_serie(conexao: sqlite3.Connection, codigo: int) -> list[tuple]:
    cursor = conexao.execute("SELECT data, valor FROM indicadores WHERE codigo = ? ORDER BY data", (codigo,))
    return cursor.fetchall()
    