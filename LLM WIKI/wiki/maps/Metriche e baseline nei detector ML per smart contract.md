---
type: map
created: 2026-05-17
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - metrics
---

# Metriche e baseline nei detector ML per smart contract

## Metriche ricorrenti

- Accuracy: comune nei classifier, ma rischiosa con class imbalance.
- Precision: utile quando i falsi positivi hanno costo operativo alto.
- Recall: critica quando mancare una vulnerabilita e piu grave di produrre alert extra.
- F1 / macro-F1: bilancia precision/recall e tratta classi multiple in modo piu simmetrico.
- mAP / ROC-AUC: usate in alcuni lavori multi-vulnerabilita o ranking-like.
- Coverage: centrale nel fuzzing, ma non equivale a detection.
- Safe/unsafe/inconclusive/timeout: tipico della verifica formale.
- Gas/runtime/storage overhead: centrale nei lavori di repair/on-chain protection.

## Baseline ricorrenti

- Oyente, Mythril, Securify/Securify2, Slither, SmartCheck, MAIAN, Manticore, ContractFuzzer, sFuzz, ILF.
- Nei paper ML compaiono anche KNN, SVM, RF, MLP, CNN, BERT/CodeBERT, GNN e varianti neurali.

## Regola pratica per leggere i risultati

- Non confrontare direttamente F1 di un classifier con coverage di un fuzzer o percentuale di safe contracts di un verifier.
- Prima di fidarsi di un numero alto, controllare dataset, split, label source, class imbalance, baseline e disponibilita del codice.
