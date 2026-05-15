---
type: source-summary
created: 2026-05-15
updated: 2026-05-15
status: seed
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/AUTOMATED MUTATION ANALYSIS FOR SMARTCONTRACT USING AMA TOOL WITH ENHANCED GA ANDMACHINE LEARNING APPROACH.pdf"
pages: 12
concepts:
  - "Mutation analysis for smart contracts"
  - "Evaluation of smart contract tools"
---

# AMA Tool - Automated Mutation Analysis for Smart Contracts

## Sintesi

Approccio di mutation analysis per valutare la qualita delle test suite di smart contract, con generazione e ottimizzazione tramite GA e machine learning.

## Contributo principale

- Tratta la mutation testing come modo per misurare efficacia dei test case.
- Propone AMA tool con enhanced genetic algorithm e machine learning.
- Si concentra sulla qualita del testing piu che sulla sola detection statica.

## Metodo / approccio

- Mutation testing
- Genetic algorithm
- Machine learning

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Mutation analysis for smart contracts]]
- [[Evaluation of smart contract tools]]

## Evidenza estratta automaticamente

- Pagine PDF: 12.
- Fonte grezza: `raw/papers/AUTOMATED MUTATION ANALYSIS FOR SMARTCONTRACT USING AMA TOOL WITH ENHANCED GA ANDMACHINE LEARNING APPROACH.pdf`.
- Abstract rilevato: Smart Contracts are the critical most popular in the Dapps Blockchain network. Smart contracts play a vital role in safety-critical products. The quality of the smart contract is a vital factor. Test cases are used to ensure the correctness of the smart contract code. The efficiency of the smart contract test suite is assessed using the mutation testing technique. The state-of-the-art tools for assessing test suite quality generate numerous mutants for execution. The test case generation-related state-of-the-art tools code and functional coverage require further research to provide better coverage. This article proposes a tool for performing automated mutation analysis (AMAT) for smart contracts in which the test cases are generated using the proposed enhanced GA used for the mutation analysis. The mutation testing utilizes the effective ...
- Conclusione rilevata: The difficulties with autonomous test case development and mutation testing in smart contracts are discussed in this article. Proposed a comprehensive mutation analysis method to address the issues. The proposed tool's performance is assessed using various measures, including average code coverage, execution time, false positive and false negative rates, recall, precision, and mutation score. Other approaches, like GA, aDynaMOSA, Improved GA, and SuMo, are used for the comparative analysis. The experimental research showed that the suggested tool performed better in terms of code coverage, branch coverage in terms of test case generation and ...

## Domande aperte

- Quali mutation operator sono specifici per Solidity o smart contract?
- Come viene misurato il costo computazionale rispetto al beneficio sui test?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.
