---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/A systematic literature review of undiscovered vulnerabilities and tools in smart contract technology.pdf"
pages: 29
concepts:
  - "Smart contract security surveys"
  - "Smart contract vulnerability datasets"
  - "Smart contract verification"
---

# SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology

## Sintesi

Revisione sistematica della letteratura 2016-2021 per individuare vulnerabilita e tecnologie smart contract poco studiate, dataset usati e confronto tra tool.

## Contributo principale

- Mappa vulnerabilita poco esplorate e limiti degli strumenti esistenti.
- Elenca dataset utili per modelli ML futuri.
- Confronta strumenti considerando vulnerabilita rilevate, falsi positivi, falsi negativi e caratteristiche operative.

## Metodo / approccio

- Systematic literature review
- Tool comparison

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Smart contract security surveys]]
- [[Smart contract vulnerability datasets]]
- [[Smart contract verification]]

## Evidenza estratta automaticamente

- Pagine PDF: 29.
- Fonte grezza: `raw/papers/A systematic literature review of undiscovered vulnerabilities and tools in smart contract technology.pdf`.
- Abstract rilevato: In recent years, smart contract technology has garnered signi ﬁcant attention due to its ability to address trust issues that traditional technologies have long struggled with. However, like any evolving tech- nology, smart contracts are not immune to vulnerabilities, and some remain underexplored, often eluding detection by existing vulnerability assessment tools. In this article, we have performed a systematic literature review of all the scienti ﬁc research and papers conducted between 2016 and 2021. The main objective of this work is to identify what vulnerabilities and smart contract technologies have not been well studied. In addition, we list all the datasets used by previous researchers that can help researchers in building more eﬃ cient machine-learning models in the future. In addition, comparisons are drawn among the smart cont...
- Conclusione rilevata: based symbolic evaluation for smart contracts. In: Proceedings of the 35th IEEE/ACM International Conference on Automated Software Engineering. Virtual Event Australia: ACM; Dec. 2020. p. 1141 –52. doi: 10.1145/ 3324884.3416646. [98] Durieux T, Ferreira JF, Abreu R, Cruz P. Empirical review of automated analysis tools on 47,587 Ethereum smart contracts. In: Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering. Seoul South Korea: ACM; Jun. 2020. p. 530 –41. doi: 10.1145/3377811.3380364 . [99] Kaleem M, Mavridou A, Laszka A. Vyper: A security comparison with solidity based on common vulnerabilities. In: 2020 2nd Con...

## Domande aperte

- Quali vulnerabilita risultano sottostudiate dopo il 2021?
- Quali dataset sono ancora disponibili e riusabili?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | SLR |
| Dataset / corpus | Letteratura 2016-2021; confronta vulnerabilita, tool e dataset usati nei lavori precedenti. |
| Metriche | Falsi positivi, falsi negativi e caratteristiche dei tool come dimensioni di confronto. |
| Baseline / confronti | Tool analysis comparativa; non un nuovo detector. |
| Vulnerabilita coperte | Vulnerabilita sottostudiate e gap rispetto agli strumenti disponibili. |
| Limiti / minacce alla validita | Copertura temporale limitata al periodo 2016-2021; richiede aggiornamento con lavori successivi. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

