# Radar de Atrasos

Análise e previsão de atrasos de voos comerciais no Brasil, usando dados
públicos reais da ANAC (base VRA — Voo Regular Ativo). Projeto de portfólio
end-to-end de Ciência de Dados: coleta → ETL → banco → análise →
machine learning → dashboard público.

## Problema

Atrasos de voos afetam passageiros e companhias todos os dias. Este projeto
busca responder: quais rotas, companhias e horários têm maior probabilidade
de atraso, e é possível prever isso a partir de dados históricos públicos?

## Arquitetura

```mermaid
flowchart LR
    A[Dados abertos ANAC<br/>Base VRA] -->|download.py| B[data/raw]
    B -->|clean.py| C[data/processed]
    C -->|load.py| D[(PostgreSQL<br/>Supabase)]
    D --> E[Notebooks<br/>Análise exploratória]
    D --> F[ml/train.py<br/>Regressão Logística + XGBoost]
    F --> G[SHAP<br/>Explicabilidade]
    D --> H[Dashboard<br/>Next.js]
    F --> H
    H -->|deploy| I[Vercel]
```

## Stack

- **ETL/Análise:** Python (pandas, requests), Jupyter notebooks
- **Banco:** PostgreSQL via Supabase
- **ML:** scikit-learn (baseline) + XGBoost, SHAP para explicabilidade
- **Dashboard:** Next.js (App Router) + Tailwind CSS, deploy na Vercel
- **Automação:** scripts executáveis via CLI, agendamento futuro via n8n

## Estrutura do repositório

```
radar-de-atrasos/
├── README.md
├── data/
│   ├── raw/               # CSVs originais da ANAC (gitignored)
│   └── processed/         # dados limpos intermediários (gitignored)
├── etl/
│   ├── download.py        # baixa os arquivos VRA da ANAC
│   ├── clean.py           # limpeza e padronização
│   ├── load.py             # carga no Supabase
│   └── migrations/        # SQL migrations versionadas
├── notebooks/
│   ├── 01_exploracao.ipynb
│   ├── 02_analise.ipynb
│   └── 03_modelo.ipynb
├── ml/
│   ├── train.py
│   └── predict.py
├── docs/
│   └── diario-de-dados.md # registro de problemas de dados e soluções
├── dashboard/              # app Next.js (criado na Fase 4)
├── .env.example
└── requirements.txt
```

## Como rodar

> Em construção — será completado a cada fase do projeto.

```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env  # preencher com as credenciais do Supabase
```

## Status do projeto

- [x] Fase 0 — Fundação (estrutura, README, .gitignore, requirements)
- [ ] Fase 1 — Download e exploração dos dados
- [ ] Fase 2 — ETL e banco (schema, migrations)
- [ ] Fase 3 — Análise (rotas, companhias, sazonalidade)
- [ ] Fase 4 — Modelo preditivo (baseline + XGBoost + SHAP)
- [ ] Fase 5 — Dashboard (Next.js + Supabase)
