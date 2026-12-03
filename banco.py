import sqlite3

def conectar(caminho="dados.db"):
    conexao = sqlite3.connect(caminho)
    return conexao

def criar_tabela(conexao):
    conexao.execute(
        """CREATE TABLE IF NOT EXISTS indicadores (
            codigo INTEGER,
            data TEXT,
            valor REAL,
            PRIMARY KEY(codigo, data)
        )"""
        )
    conexao.commit()

def salvar_serie(conexao, codigo, dados):
    for item in dados:
        conexao.execute(
            """INSERT OR IGNORE INTO indicadores (codigo, data, valor) VALUES (?, ?, ?)""", 
            (codigo, item['data'].strftime("%Y-%m-%d"), item['valor'])
        )
    conexao.commit()

def ler_serie(conexao, codigo):
    cursor = conexao.execute("SELECT data, valor FROM indicadores WHERE codigo = ? ORDER BY data", (codigo,))
    return cursor.fetchall()
    