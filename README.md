# ARA 1514 — Bank Fee Auditor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1514 logo">

> Read a statement like a ruler: spot unexpected fees, duplicates and interest in plain language.

## What it does

**Bank Fee Auditor** (Python, local-first) — bank fees and interest auditor with plain summary. UI metaphor: *bank statement ruler*, accent `#f87171`, dark premium glass dashboard. The web interface is complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and the preference saved in `localStorage`.

## Screenshot

![print](assets/print.png)

## Deterministic demo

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

## Chart

![chart](assets/grafico.svg)

## Run it

```bash
./bin/ara1514 serve          # http://127.0.0.1:15140
./bin/ara1514 --version
make check
```

## Local API

- `GET /api/health` → `{"ok":true,"agente":"ara1514","porta":15140}`
- `GET /api/demo` → deterministic demo result (reference date 2026-12-18, fictional data)
- `POST /api/audit` → JSON body like `exemplo/tarifas.json`

## Tests

```bash
make check   # tests + demo + chart diff + example command, in a clean copy too
```

Tests cover the domain core, the three interface languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacy

Runs only on `127.0.0.1`, standard library only, zero dependencies, no account, no telemetry and no external network calls. Your JSON stays on your machine.

## Honest limits

Honest limit: general information and organization only — not legal advice and no substitute for a lawyer, consumer-protection body, bank ombudsman or official authority. Rules and deadlines vary by country and contract; verify before acting.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
