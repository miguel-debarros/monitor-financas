from coleta import buscar_serie
import banco

dados = buscar_serie(432, "01/11/2026", "03/12/2026")

# for item in dados:
#    print(f"{item['data']:%d/%m/%Y} - {item['valor']}")

conexao = banco.conectar("dados.db")
banco.criar_tabela(conexao)
banco.salvar_serie(conexao, 432, dados)

linhas = banco.ler_serie(conexao, 432)
for data, valor in linhas: 
    print(f"{data} - {valor}")

conexao.close()
