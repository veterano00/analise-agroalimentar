# 🌾 Pipeline de Análise de Inspeções Agroalimentares

Projeto de análise de dados simulando inspeções de qualidade em produtos da cadeia agroalimentar.
Desenvolvido para demonstrar habilidades em Python, Pandas e SQL.

## 🛠️ Tecnologias utilizadas

- **Python 3** — linguagem base
- **Pandas** — manipulação e análise de dados tabulares
- **SQLite** — banco de dados relacional leve (via `sqlite3`, nativo do Python)
- **Matplotlib** — visualização de dados
- **Jupyter Notebook** — ambiente interativo de análise

## 📁 Estrutura do projeto

```
analise-agroalimentar/
├── gerar_dados.py    # Gera o dataset fictício de inspeções
├── analise.ipynb     # Notebook principal com toda a análise
├── inspecoes.csv     # Dataset gerado (criado ao rodar gerar_dados.py)
└── README.md         # Este arquivo
```

## 🚀 Como executar

1. Clone o repositório e acesse a pasta do projeto
2. Instale as dependências:
   ```bash
   pip install pandas matplotlib jupyter
   ```
3. Gere o dataset:
   ```bash
   python gerar_dados.py
   ```
4. Abra o notebook de análise:
   ```bash
   jupyter notebook analise.ipynb
   ```

## 📊 O que o projeto faz

1. **Geração de dados** — simula 200 registros de inspeções com produto, fornecedor, temperatura, pH e resultado
2. **Limpeza de dados** — verificação de nulos, tipos de dados e inconsistências com Pandas
3. **Armazenamento em banco de dados** — exporta os dados para SQLite
4. **Consultas SQL** — responde perguntas de negócio via queries
5. **Visualização** — gráfico de resultados por produto

## 💡 Perguntas de negócio respondidas

- Qual fornecedor tem mais reprovações?
- Qual produto apresenta maior taxa de não conformidade?
- Como os resultados se distribuem ao longo dos meses?
