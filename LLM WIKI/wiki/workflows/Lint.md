---
type: workflow
created: 2026-05-15
updated: 2026-05-15
status: active
tags:
  - workflow
  - llm-wiki
sources:
  - "[[LLM Wiki - File di idee]]"
---

# Lint

Procedura di controllo salute del wiki.

## Checklist

- Pagine non presenti in `index.md`.
- Link rotti o pagine fantasma.
- Concetti importanti senza pagina.
- Pagine orfane senza link in ingresso.
- Duplicati o sovrapposizioni.
- Contraddizioni tra pagine.
- Claim senza fonte.
- Pagine stantie rispetto a fonti piu' recenti.
- Lacune che meritano nuove fonti o web search.

## Output

Un lint dovrebbe produrre:

- problemi trovati;
- priorita' di correzione;
- pagine da creare o fondere;
- fonti da cercare;
- eventuali correzioni applicate;
- voce in `log.md`.

