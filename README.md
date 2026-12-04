# Monitor de Finanças

Projeto que criei para aprender Python e tratamento de dados na prática. Para que fosse um problema real, juntei o estudo com um interesse meu: finanças e economia.

O programa coleta indicadores econômicos oficiais, guarda o histórico em um banco de dados e gera análises simples, como o IPCA acumulado em 12 meses.

## O que ele faz

- **Coleta** indicadores da API pública do Banco Central (SGS – Sistema Gerenciador de Séries Temporais)
- **Armazena** os dados em um banco SQLite, sem duplicar registros quando roda de novo
- **Analisa** os dados com SQL: último valor de cada indicador, média mensal e IPCA acumulado em 12 meses

## Indicadores

| Código SGS | Indicador | Frequência |
|---|---|---|
| 432 | Selic (meta definida pelo Copom, % a.a.) | Diária |
| 12 | CDI (% a.d.) | Diária |
| 433 | IPCA (% no mês) | Mensal |

## Tecnologias

- Python 3
- [requests](https://requests.readthedocs.io/) para as requisições HTTP
- SQLite (módulo `sqlite3`, que já vem com o Python)

## Estrutura

```
monitor-financas/
├── coleta.py      # busca os dados na API do Banco Central
├── banco.py       # cria a tabela, salva e lê os dados no SQLite
├── analise.py     # consultas e cálculos sobre os dados
├── main.py        # junta as etapas: coleta → armazenamento → análise
└── requirements.txt
```

## Decisões que tomei e por quê

- **Chave primária composta `(codigo, data)`:** a mesma data aparece em séries diferentes e a mesma série aparece em várias datas, mas o par nunca se repete.
- **`INSERT OR IGNORE`:** se o programa rodar de novo, os dias que já estão no banco são ignorados. Só entram os dados novos.
- **Datas no formato ISO (`AAAA-MM-DD`):** o SQLite não tem tipo de data, e nesse formato a ordem alfabética coincide com a cronológica.
- **Duas formas de coleta:** `buscar_serie` busca um período inteiro (carga histórica) e `coletar_ultimos` busca só os valores mais recentes (carga incremental, para a atualização diária).
- **Consultas parametrizadas (`?`):** os valores nunca são montados dentro do texto do SQL, o que evita SQL injection.
- **IPCA acumulado por multiplicação:** a inflação se acumula mês a mês (juros sobre juros), então o cálculo multiplica os fatores `(1 + taxa/100)` em vez de somar as taxas.

## Como rodar

Pré-requisitos: Python 3 e Git instalados.

```bash
git clone git@github.com:miguel-debarros/monitor-financas.git
cd monitor-financas
python -m venv .venv
```

Ative o ambiente virtual:

- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

Instale as dependências e rode:

```bash
python -m pip install -r requirements.txt
python main.py
```

O arquivo `dados.db` é criado automaticamente na primeira execução.

## Exemplo de saída

```
----- Selic -----
2026-11-29 - 13.75
2026-11-30 - 13.75
2026-12-01 - 13.75
2026-12-02 - 13.75
2026-12-03 - 13.75

----- CDI -----
2026-11-25 - 0.050788
2026-11-26 - 0.050788
2026-11-27 - 0.050788
2026-11-30 - 0.050788
2026-12-01 - 0.050788

----- IPCA -----
2026-06-01 - 0.16
2026-07-01 - 0.07
2026-08-01 - -0.32
2026-09-01 - 0.82
2026-10-01 - 0.14

Selic atual: 13.75% a.a. (em 2026-12-03)

2025-01 - CDI médio: 0.0458
2025-02 - CDI médio: 0.0490
2025-03 - CDI médio: 0.0505
2025-04 - CDI médio: 0.0525
2025-05 - CDI médio: 0.0539
2025-06 - CDI médio: 0.0546
2025-07 - CDI médio: 0.0551
2025-08 - CDI médio: 0.0551
2025-09 - CDI médio: 0.0551
2025-10 - CDI médio: 0.0551
2025-11 - CDI médio: 0.0551
2025-12 - CDI médio: 0.0551
2026-01 - CDI médio: 0.0551
2026-02 - CDI médio: 0.0551
2026-03 - CDI médio: 0.0548
2026-04 - CDI médio: 0.0542
2026-05 - CDI médio: 0.0534
2026-06 - CDI médio: 0.0530
2026-07 - CDI médio: 0.0525
2026-08 - CDI médio: 0.0518
2026-09 - CDI médio: 0.0512
2026-10 - CDI médio: 0.0508
2026-11 - CDI médio: 0.0508
2026-12 - CDI médio: 0.0508

IPCA acumulado em 12 meses: 4.63%
```

## O que aprendi

- Consumir uma API REST com `requests`, tratando timeout, erros HTTP e falta de conexão
- Converter dados recebidos como texto (datas e números) para os tipos certos
- Modelar uma tabela, evitar duplicatas e fazer consultas com `GROUP BY`, `AVG` e `LIMIT`
- Organizar o código em módulos com responsabilidades separadas
- Usar type hints para deixar as funções mais claras

## Próximos passos

- [ ] Alertas e relatório semanal pelo Telegram
- [ ] Execução diária automática (agendador do sistema ou GitHub Actions)
- [ ] Testes automatizados com `pytest`
- [ ] Painel com gráficos dos indicadores
- [ ] Migração para PostgreSQL com Docker