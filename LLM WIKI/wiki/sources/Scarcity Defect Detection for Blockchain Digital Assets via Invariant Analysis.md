---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/A_Detection_Method_for_Scarcity_Defect_of_Blockchain_Digital_Asset_based_on_Invariant_Analysis.pdf"
pages: 12
concepts:
  - "Smart contract vulnerability detection"
  - "Formal methods for smart contracts"
---

# Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis

## Sintesi

Metodo specifico per rilevare difetti di scarsita negli asset digitali blockchain usando invarianti di trasferimento e swap.

## Contributo principale

- Introduce otto scarcity defects in tre categorie.
- Propone transfer invariant e swap invariant come test oracle.
- Il focus e la conservazione corretta della quantita o scarsita degli asset gestiti da contratti.

## Metodo / approccio

- Invariant analysis
- Test oracle

## Vulnerabilita menzionate

- Scarcity defects

## Collegamenti concettuali

- [[Smart contract vulnerability detection]]
- [[Formal methods for smart contracts]]

## Evidenza estratta automaticamente

- Pagine PDF: 12.
- Fonte grezza: `raw/papers/A_Detection_Method_for_Scarcity_Defect_of_Blockchain_Digital_Asset_based_on_Invariant_Analysis.pdf`.
- Abstract rilevato: —Blockchain Digital Assets (BDAs) are intangible assets issued based on blockchain, providing a new paradigm for managing digital assets. Smart contracts are programs running on the blockchain and enhance the flexibility of BDA in a programmable way. However, scarcity defects in smart contracts can lead to abnormal changes in the number of BDA and affect their worth. Software invariants are logical assertions that a program fragment needs to remain faithful during execution and work well in defect detection. This paper studies the scarcity defect detection method of smart contract digital assets based on invariant analysis for the first time. First, we point out eigh t scarcity defects in three categories and describe their example s. Next, we propose two invariants —transfer invariant and swap invariant—that should be maintained in digit...
- Conclusione rilevata: , our method can effectively detect scarcity defects and also can enhance other smart contact tools such as fuzzing tool. VI. R ELATED WORK Smart contracts based on blockchain platforms are often used to manage BDA, and their security is also highly valued. Research related to smart contract defect detection has received extensive attention. In the research of smart contract defect types, Atzei et al. [15] systematically expounded the security defects of Ethereum and its high-level programming language Solidity for the first time, and divided 12 Ethereum smart contract defects into three categories: Solidity, EVM and blockchain. Dika et al. [...

## Domande aperte

- I difetti di scarsita si sovrappongono a classi SWC note o richiedono una tassonomia separata?
- Gli invarianti sono generalizzabili fuori dagli asset fungibili e swap?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | invariant + fuzzing |
| Dataset / corpus | Due dataset: real-world scarcity defects e ManuInject con 19 contratti tipici e 22 difetti iniettati. |
| Metriche | Precision e recall; ConFuzzius-BI migliora ConFuzzius, con alta precisione ma recall limitata. |
| Baseline / confronti | ConFuzzius. |
| Vulnerabilita coperte | Otto scarcity defects in tre categorie; transfer invariant e swap invariant. |
| Limiti / minacce alla validita | Recall dipende dalla capacita del fuzzing di triggerare il difetto; dominio ristretto a digital asset/scarcity. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

