---
type: map
created: 2026-05-18
updated: 2026-05-18
status: active
tags:
  - llm-wiki
  - smart-contract-security
  - tools
sources:
  - "[[Smart Contract Security Papers]]"
---

# Catalogo tool smart contract security

Mappa di accompagnamento per l'export Excel dei tool citati nel corpus smart contract security.

## Artefatto

- Excel: [tool_corpus_smart_contract_security.xlsx](tool_corpus_smart_contract_security.xlsx)
- Righe: 102 tool/framework/resource deduplicati.
- Colonne: Tool, Description, Article Introducer, Paper Title, Paper MD Link, Open Source, Link, Year, Pub. Date, Last Update, Source Language.

## Criteri

- Inclusi analyzer, fuzzer, verifier, repair tool, framework ML/DL nominati e risorse/tool di benchmark o data collection citati dai paper.
- Esclusi algoritmi generici quando non sono presentati come tool nominati.
- `Paper Title` e `Paper MD Link` indicano la scheda `.md` della wiki in cui il tool e' stato estratto o citato.
- `Last Update` e `Source Language` sono stati arricchiti dai repository GitHub pubblici quando il link era disponibile; altrimenti il campo resta `Non documentato`.
- `Open Source` usa `si` quando la fonte o il repository indica disponibilita' pubblica del codice; `no` quando la fonte segnala assenza di codice o solo demo/tool online; `Non documentato` quando il corpus non basta a stabilirlo.
