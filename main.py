from coleta import buscar_serie
import banco
import analise

series = {432: "Selic", 12: "CDI", 433: "IPCA"}

conexao = banco.conectar("dados.db")
banco.criar_tabela(conexao)

for s in series:
    dados = buscar_serie(s, "01/01/2025", "01/12/2026")
    banco.salvar_serie(conexao, s, dados)

for codigo, nome in series.items():
    print()
    print(f'----- {nome} -----')
    linhas = banco.ler_serie(conexao, codigo)
    for data, valor in linhas[-5:]:
        print(f"{data} - {valor}")

print()
data, valor = analise.ultimo_valor(conexao, 432)
print(f"Selic atual: {valor}% a.a. (em {data})")

print()
for mes, media in analise.media_mensal(conexao, 12):
    print(f"{mes} - CDI médio: {media:.4f}")

print()
ipca = analise.ipca_acumulado_12m(conexao)
print(f"IPCA acumulado em 12 meses: {ipca:.2f}%")

conexao.close()
