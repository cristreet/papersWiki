---
type: source-summary
created: 2026-05-15
updated: 2026-05-15
status: seed
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/ConFuzzius_A_Data_Dependency-Aware_Hybrid_Fuzzer_for_Smart_Contracts.pdf"
pages: 17
concepts:
  - "Smart contract fuzzing"
  - "Smart contract vulnerability detection"
  - "Smart contract verification"
---

# ConFuzzius - Data Dependency-Aware Hybrid Fuzzer for Smart Contracts

## Sintesi

Fuzzer ibrido per smart contract che usa analisi delle dipendenze dati, genetic algorithm e symbolic execution per trovare bug profondi.

## Contributo principale

- Risponde al limite dei fuzzers che trovano soprattutto bug superficiali.
- Combina fuzzing evolutivo e symbolic execution.
- Usa data dependency analysis per migliorare copertura e ridurre falsi negativi.

## Metodo / approccio

- Hybrid fuzzing
- Data dependency analysis
- Genetic algorithm
- Symbolic execution

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Smart contract fuzzing]]
- [[Smart contract vulnerability detection]]
- [[Smart contract verification]]

## Evidenza estratta automaticamente

- Pagine PDF: 17.
- Fonte grezza: `raw/papers/ConFuzzius_A_Data_Dependency-Aware_Hybrid_Fuzzer_for_Smart_Contracts.pdf`.
- Abstract rilevato: —Smart contracts are Turing-complete programs that are executed across a blockchain. Unlike traditional programs, once deployed, they cannot be modiﬁed. As smart contracts carry more value, they become more of an exciting target for attackers. Over the last years, they suffered from exploits costing millions of dollars due to simple programming mistakes. As a result, a variety of tools for detecting bugs have been proposed. Most of these tools rely on symbolic execution, which may yield false positives due to over-approximation. Recently, many fuzzers have been proposed to detect bugs in smart contracts. However, these tend to be more effective in ﬁnding shallow bugs and less effective in ﬁnding bugs that lie deep in the execution, therefore achieving low code coverage and many false negatives. An alternative that has proven to achieve go...
- Conclusione rilevata: Non ancora estratta pulitamente nella prima passata.

## Domande aperte

- Quali bug profondi trova che fuzzers tradizionali mancano?
- Quanto costa la componente symbolic execution in termini di scalabilita?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.
