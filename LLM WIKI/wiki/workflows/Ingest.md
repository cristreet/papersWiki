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

# Ingest

Procedura per acquisire una nuova fonte nel vault.

## Passi

1. Salvare o individuare la fonte in `raw/sources/`.
2. Leggere la fonte e identificare tesi, fatti, concetti, entita', tensioni e domande aperte.
3. Creare una scheda fonte in `wiki/sources/`.
4. Aggiornare pagine concetto, entita', workflow e mappe collegate.
5. Segnalare contraddizioni o revisioni rispetto a pagine esistenti.
6. Aggiornare `index.md`.
7. Appendere una voce in `log.md`.
8. Riassumere all'utente cosa e' cambiato.

## Output minimo

- Una scheda fonte.
- Almeno un link dall'indice.
- Una voce nel log.

## Output ideale

- Scheda fonte.
- Pagine concetto aggiornate.
- Eventuali entita' nuove.
- Domande aperte.
- Cross-link bidirezionali.
- Sintesi delle implicazioni.

