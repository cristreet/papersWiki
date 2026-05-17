---
type: map
created: 2026-05-17
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - vulnerabilities
---

# Tassonomia vulnerabilita smart contract

## Classi ricorrenti nel corpus

- Reentrancy / SWC-107.
- Arithmetic overflow/underflow / SWC-101.
- Access control e visibility issues / SWC-100, SWC-105, SWC-106, SWC-108.
- Unchecked low-level calls / SWC-104.
- Denial of Service e gas-related issues / SWC-113, SWC-126, SWC-128.
- Timestamp dependence e block value misuse / SWC-116.
- Transaction ordering dependence / front running / SWC-114.
- Bad randomness / weak entropy.
- Unsafe delegatecall / SWC-112.
- Scarcity defects per blockchain digital assets: categoria domain-specific non perfettamente allineata a SWC.
- Functional bugs oltre security bugs: evidenziati dalle SLR come area distinta ma collegata.

## Osservazione trasversale

Il corpus conferma un disallineamento tra tassonomie pratiche, SWC/DASP e vulnerabilita effettivamente targettate dagli strumenti. Alcune classi sono sovra-studiate, soprattutto reentrancy e arithmetic, mentre altre restano meno coperte o trattate come casi speciali.

## Paper guida

- [[Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts]]
- [[Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair]]
- [[SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology]]
- [[Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis]]