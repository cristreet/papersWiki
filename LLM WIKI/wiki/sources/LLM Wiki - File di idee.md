---
type: source-summary
created: 2026-05-15
updated: 2026-05-15
status: active
tags:
  - llm-wiki
  - second-brain
raw_source: "[[2026-05-15 - LLM Wiki - File di idee]]"
---

# LLM Wiki - File di idee

## Sintesi

Questa fonte definisce il pattern [[LLM Wiki]]: invece di usare un LLM solo per recuperare frammenti da documenti grezzi, l'agente costruisce e mantiene un [[Wiki persistente]] di pagine markdown interlinkate. Il wiki diventa un artefatto cumulativo: accumula sintesi, cross-reference, contraddizioni, domande aperte e risposte salvate.

## Tesi centrale

Il valore non sta solo nel recuperare informazioni al momento della domanda, ma nel compilare conoscenza nel tempo. L'LLM fa manutenzione continua del wiki; l'utente cura le fonti, guida le priorita' e formula domande.

## Punti chiave

- Il RAG classico tende a riscoprire conoscenza a ogni query.
- Il wiki persistente accumula struttura, sintesi e link.
- Le fonti grezze restano immutabili e fungono da source of truth.
- Il wiki e' scritto e mantenuto dall'agente.
- Lo schema operativo disciplina come l'agente ingerisce, risponde e fa manutenzione.
- `index.md` aiuta la navigazione contenutistica.
- `log.md` conserva la cronologia delle operazioni.
- Le risposte importanti possono diventare nuove pagine del wiki.

## Concetti collegati

- [[LLM Wiki]]
- [[Wiki persistente]]
- [[Ingest]]
- [[Query]]
- [[Lint]]

## Implicazioni per questo vault

Questo vault deve essere trattato come una codebase di conoscenza. Obsidian e' l'ambiente di lettura e navigazione; l'agente e' il manutentore; le pagine markdown sono il prodotto vivo del lavoro.

## Domande aperte

- Quali domini personali devono avere priorita' nel second brain?
- Quanto supervisionato deve essere l'ingest: uno a uno, batch leggero, o batch profondo?
- Quali metadati frontmatter saranno davvero utili nel tempo?
- Quando conviene aggiungere ricerca full-text o strumenti come qmd?

