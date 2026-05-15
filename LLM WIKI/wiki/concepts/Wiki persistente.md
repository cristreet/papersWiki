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

# Wiki persistente

Un wiki persistente e' un artefatto cumulativo che conserva sintesi, link, contraddizioni e interpretazioni tra una sessione e l'altra. A differenza di un sistema che recupera frammenti solo al momento della query, il wiki mantiene una memoria strutturata gia' lavorata.

## Differenza rispetto al RAG classico

Nel RAG tradizionale, la conoscenza viene recuperata e ricombinata al momento della domanda. Nel wiki persistente, la conoscenza viene integrata una volta, poi raffinata quando arrivano nuove fonti o nuove domande.

## Benefici

- Sintesi gia' disponibili.
- Cross-reference gia' presenti.
- Contraddizioni gia' evidenziate.
- Risposte importanti salvate come nuove pagine.
- Manutenzione distribuita su ogni ingest invece che concentrata al momento della domanda.

## Rischi

- Se le fonti non sono tracciate, il wiki puo' diventare opinione non verificabile.
- Se l'indice non viene aggiornato, la navigazione degrada.
- Se le contraddizioni non vengono segnalate, le vecchie sintesi possono sembrare piu' solide di quanto siano.

## Vedi anche

- [[LLM Wiki]]
- [[Ingest]]
- [[Lint]]

