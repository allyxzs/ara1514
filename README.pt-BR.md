# ARA 1514 — Auditor de Tarifas Bancárias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1514 logo">

> Leia o extrato como uma régua: encontre tarifas inesperadas, duplicidades e juros em linguagem simples.

## O que faz

**Auditor de Tarifas Bancárias** (Python, local-first) — bank fees and interest auditor with plain summary. UI metaphor: *bank statement ruler*, accent `#f87171`, dark premium glass dashboard. The web interface is complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and the preference saved in `localStorage`.

## Print da interface

![print](assets/print.png)

## Demonstração determinística

```bash
./bin/ara1514 demo
./bin/ara1514 audit exemplo/tarifas.json
```

```text
{
  "agente": "ara1514",
  "reference_date": "2026-12-18",
  "total": 214.65,
  "unexpected_total": 97.35,
  "interest_total": 87.45,
  "duplicates": 1,
  "summary": "You paid 214.65 in fees and interest in this statement. 97.35 was not expected, 87.45 was interest, and 1 charge(s) look duplicated. Ask the bank to explain or refund the flagged items in writing.",
  "metrics": [
    {
      "label": "total fees",
      "value": "214.65"
    },
    {
      "label": "unexpected",
      "value": "97.35"
    },
    {
      "label": "possible duplicates",
      "value": "1"
    }
  ],
  "rows": [
    "2026-11-03 · Monthly account package · 29.90 · package · expected",
    "2026-11-03 · Monthly account package · 29.90 · package · expected",
    "2026-11-14 · Overdraft interest · 87.45 · interest · UNEXPECTED",
    "2026-11-20 · Card annuity · 45.00 · card · expected",
    "2026-12-02 · SMS alerts · 9.90 · alerts · UNEXPECTED",
    "2026-12-09 · Wire transfer fee · 12.50 · transfer · expected",
    "Possible duplicate: 2026-11-03 · Monthly account package · 29.90"
  ],
  "notes": [
    "You paid 214.65 in fees and interest in this statement. 97.35 was not expected, 87.45 was interest, and 1 charge(s) look duplicated. Ask the bank to explain or refund the flagged items in writing.",
    "Compare with your account package contract before disputing.",
    "General information only — not f
…
```

## Gráfico

![chart](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1514 serve          # http://127.0.0.1:15140
./bin/ara1514 --version
make check
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1514","porta":15140}`
- `GET /api/demo` → deterministic demo result (reference date 2026-12-18, fictional data)
- `POST /api/audit` → JSON body like `exemplo/tarifas.json`

## Testes

```bash
make check   # tests + demo + chart diff + example command, in a clean copy too
```

Tests cover the domain core, the three interface languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacidade

Roda só em `127.0.0.1`, só biblioteca padrão, zero dependências, sem conta, sem telemetria e sem chamadas externas. Seu JSON fica na sua máquina.

## Limites honestos

Limite honesto: apenas informação geral e organização — não é aconselhamento jurídico e não substitui advogado, órgão de defesa do consumidor, ouvidoria do banco ou autoridade oficial. Regras e prazos variam por país e contrato; verifique antes de agir.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
