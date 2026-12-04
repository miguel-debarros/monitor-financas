from coleta import buscar_serie
import banco

series = {432: "Selic", 12: "CDI", 433: "IPCA"}

conexao = banco.conectar("dados.db")
banco.criar_tabela(conexao)

for s in series:
    dados = buscar_serie(s, "01/01/2025", "01/12/2026")
    banco.salvar_serie(conexao, s, dados)

for codigo, nome in series.items():
    print(f'----- {nome} -----')
    linhas = banco.ler_serie(conexao, codigo)
    for data, valor in linhas[-5:]:
        print(f"{data} - {valor}")

conexao.close()
