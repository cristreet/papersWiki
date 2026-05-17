---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/Automation and smart materials in detecting smart contracts vulnerabilities in Blockchain using deep learning.pdf"
pages: 7
concepts:
  - "Machine learning for smart contract security"
  - "Smart contract vulnerability detection"
---

# Deep Learning Models for Detecting Smart Contract Vulnerabilities

## Sintesi

Paper applicativo che usa modelli deep learning per classificare vulnerabilita come reentrancy, tx.origin e denial of service.

## Contributo principale

- Valuta classificazione binaria, multiclass e multilabel.
- Riporta risultati elevati su dataset preparati dagli autori.
- La conclusione segnala una limitazione importante: stesso dataset usato per training e testing nella fase corrente.

## Metodo / approccio

- Deep learning
- Binary classification
- Multiclass classification
- Multilabel classification

## Vulnerabilita menzionate

- Reentrancy
- tx.origin
- Denial of Service

## Collegamenti concettuali

- [[Machine learning for smart contract security]]
- [[Smart contract vulnerability detection]]

## Evidenza estratta automaticamente

- Pagine PDF: 7.
- Fonte grezza: `raw/papers/Automation and smart materials in detecting smart contracts vulnerabilities in Blockchain using deep learning.pdf`.
- Abstract rilevato: Smart contracts are a vital component of applications being built by blockchain or distributed ledger technology. Smart contracts consists of computer code that composed set of rules agreed upon by the involved parties. When these predeﬁned conditions or rules are satisﬁed by the transactions initiated by parties, the smart contract executes itself to complete the transaction. Normally, while performing transactions with agreements involving multiple parties, a third party have to be involve to verify all the information, which makes it complex and time consuming process. Smart contracts simplify this pro- cess by eliminating the third party and automating the process, enabling the stakeholders to perform transactions directly with each other. Smart contract itself is replicated among multiple nodes of a block- chain there by giving beneﬁ...
- Conclusione rilevata: & future work This paper proposed different deep learning models to identify mainly security related vulnerabilities which are reentrancy, trans- action origin(Tx.origin) and Denial of Service (DOS) using three classiﬁcation techniques which are binary, multi class and multi label classiﬁcations. Proposed DL techniques are practically imple- mented and tested on datasets and giving satisfactory results i.e. more than 97% with less time. Right now in the proposed work, we have prepared quality datasets with thousand rows approxi- mately and same dataset is considered for both training and testing purpose, so we have been getting better results...

## Domande aperte

- I risultati restano validi con split indipendenti o cross-project?
- Il dataset e abbastanza grande e pubblico da supportare replica?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | DL classifier |
| Dataset / corpus | Dataset generati da source code/AST; programmi e dataset dichiarati disponibili su GitHub. |
| Metriche | Accuracy per classificazione binaria, multiclass e multilabel. |
| Baseline / confronti | Confronto narrativo con Mythril, Oyente e Securify. |
| Vulnerabilita coperte | Reentrancy, tx.origin, Denial of Service. |
| Limiti / minacce alla validita | Il paper stesso indica dataset piccolo e stesso dataset usato per training/testing nella fase corrente; rischio alto di sovrastima. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

