---
type: concept
created: 2026-05-15
updated: 2026-05-15
status: seed
tags:
  - llm-wiki
sources:
  - "[[LLM Wiki - File di idee]]"
---

# LLM Wiki

Un LLM Wiki e' una knowledge base personale o di gruppo in cui un agente LLM mantiene un insieme persistente di pagine markdown sopra una raccolta di fonti grezze. L'obiettivo e' far comporre la conoscenza nel tempo invece di lasciarla dispersa in chat, file isolati o risposte temporanee.

## Componenti

- `raw/`: fonti immutabili.
- `wiki/`: pagine generate e mantenute dall'agente.
- `Agent.md`: schema operativo e convenzioni.
- `index.md`: catalogo contenutistico.
- `log.md`: cronologia append-only.

## Ruoli

- Utente: sceglie fonti, direzioni, domande e priorita'.
- Agente: legge, sintetizza, aggiorna pagine, collega concetti, registra operazioni e segnala lacune.
- Obsidian: ambiente di navigazione, lettura e visualizzazione del grafo.

## Quando usare questo pattern

Funziona bene quando la conoscenza si accumula nel tempo: ricerca, studio, note personali, libri, due diligence, pianificazione, analisi competitiva, hobby profondi e wiki interni di team.

## Vedi anche

- [[Wiki persistente]]
- [[Ingest]]
- [[Query]]
- [[Lint]]

