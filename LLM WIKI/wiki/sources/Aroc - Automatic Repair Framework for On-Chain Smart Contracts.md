---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/Aroc_An_Automatic_Repair_Framework_for_On-Chain_Smart_Contracts.pdf"
pages: 19
concepts:
  - "Smart contract repair"
  - "Smart contract vulnerability detection"
---

# Aroc - Automatic Repair Framework for On-Chain Smart Contracts

## Sintesi

Framework di riparazione on-chain che protegge contratti gia deployati generando patch contract che bloccano transazioni malevole.

## Contributo principale

- Affronta il problema che i contratti deployati non sono modificabili.
- Ripara senza cambiare il codice del contratto originale, usando patch contract.
- Dimostra il meccanismo su reentrancy, arithmetic bugs e unchecked low-level calls.

## Metodo / approccio

- Patch contracts
- On-chain repair
- Path constraints

## Vulnerabilita menzionate

- Reentrancy
- Arithmetic bugs
- Unchecked low-level calls

## Collegamenti concettuali

- [[Smart contract repair]]
- [[Smart contract vulnerability detection]]

## Evidenza estratta automaticamente

- Pagine PDF: 19.
- Fonte grezza: `raw/papers/Aroc_An_Automatic_Repair_Framework_for_On-Chain_Smart_Contracts.pdf`.
- Abstract rilevato: —Ongoing smart contract attack events have seriously impeded the practical application of blockchain. Although lots of researches have been conducted, they mostly focus on off-chain vulnerability detection. However , smart contracts cannot be modiﬁed once they have been deployed on-chain, thus existing techniques cannot protect those deployed contracts from being attacked. T o mitigate this problem, we propose a general smart contract repairer named Aroc, which can automatically patch vulnerable deployed contracts without changing the contract codes. The core insight of Aroc is to generate patch contracts to abort malicious transactions in advance. Taking the three most serious bug types (i.e., reentrancy , arithmetic bugs, and unchecked low-level checks) as examples, we present how Aroc automatically repairs them on-chain. We conduct abu...
- Conclusione rilevata: , comparing with the original EVM, NC and VC introduce an average of 4.40% and 6.52% additional time overheads and an average of 1.23% and 1.86% additional storage overheads respectively. 7D ISCUSSION Although we only realize repair for three bug types in this paper, Aroc can play more roles in the contract ecology envi- ronment. First, Aroc has a good extensibility. Since three modules in Aroc are loosely-coupled, IEM can extract path constraints for other bug types. As long as more repair tem- plates are placed into PSM, Aroc can repair more bugs. For instance, Aroc can also easily be extended to repair speciﬁc access control vulnerabilitie...

## Domande aperte

- Quali assunzioni servono per intercettare o abortire transazioni prima del danno?
- La riparazione introduce rischi di centralizzazione o nuovi failure mode?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | repair |
| Dataset / corpus | Quattro famiglie di dataset, inclusi SmartBugs, EVMPatch, ContractGuard e casi CVE/real-life. |
| Metriche | Patching ratio, recall, false alarms, deployment/runtime overhead, gas, code size, time/storage overhead. |
| Baseline / confronti | ContractGuard ed EVMPatch. |
| Vulnerabilita coperte | Reentrancy, arithmetic bugs, unchecked low-level calls. |
| Limiti / minacce alla validita | Non ripara tutti i contratti; limiti su cross-function reentrancy, binding patch/contratto e casi dove l'attacco non e riproducibile. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

