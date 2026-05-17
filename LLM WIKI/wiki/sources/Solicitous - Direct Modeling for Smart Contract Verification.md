---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/A Solicitous Approach to Smart Contract Verification.pdf"
pages: 28
concepts:
  - "Smart contract verification"
  - "Formal methods for smart contracts"
---

# Solicitous - Direct Modeling for Smart Contract Verification

## Sintesi

Approccio di verifica formale per Solidity basato su direct modeling e vincoli Horn, pensato per evitare passaggi intermedi che introducono imprecisione.

## Contributo principale

- Introduce il direct modeling per tradurre semanticamente Solidity verso CHC.
- Mira a produrre invarianti di sicurezza e controesempi usando solver CHC.
- Si colloca nella linea della verifica automatica, non del rilevamento statistico.

## Metodo / approccio

- Constrained Horn Clauses
- Direct modeling
- Automated verification

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Smart contract verification]]
- [[Formal methods for smart contracts]]

## Evidenza estratta automaticamente

- Pagine PDF: 28.
- Fonte grezza: `raw/papers/A Solicitous Approach to Smart Contract Verification.pdf`.
- Abstract rilevato: 15 A Solicitous Approach to Smart Contract Verification RODRIGO OTONI,Università della Svizzera italiana MATTEO MARESCOTTI,Meta LEONARDO ALT,Ethereum Foundation PATRICK EUGSTER,Università della Svizzera italiana and Purdue University ANTTI HYVÄRINENand NATASHA SHARYGINA,Università della Svizzera italiana Smartcontractsaretemptingtargetsofattacks,astheyoftenholdandmanipulatesignificantfinancialassets, are immutable after deployment, and have publicly available source code, with assets estimated in the order of millions of dollars being lost in the past due to vulnerabilities. Formal verification is thus a necessity, but smart contracts challenge the existing highly efficient techniques routinely applied in the symbolic verifica- tion of software, due to specificities not present in general programming languages. A common feature of existin...
- Conclusione rilevata: In this article we presented a novel approach to the automated verification of smart contracts, called direct modeling, which allows us to bypass intermediary steps commonly found in current verificationapproaches.OurapproachisinstantiatedtotheSoliditylanguageandtargetstheCHC formalism,leadingtoCHCmodelsthat(i)formallycapturethesemanticfeaturesspecificofsmart contracts, (ii) enable efficient fully automated verification of contracts’ properties, and (iii) can directly exploit powerful CHC solvers for the production of both safe inductive invariants and CEXs.WeimplementedourapproachinSolicitous,theCHCmodelcheckingengineoftheSolid- itycompiler’...

## Domande aperte

- Quali proprieta verifica meglio rispetto agli approcci basati su bytecode o IR?
- Quanto scala su contratti complessi e reali?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | formal verification |
| Dataset / corpus | 22,446 contratti real-world Ethereum con assert, 33,197 proprieta; contratti deployati in un periodo di 27 mesi. |
| Metriche | Numero di contratti safe/unsafe/inconclusive/timeout; runtime con timeout a 60s. |
| Baseline / confronti | Solc-Verify, VeriSol, Mythril. |
| Vulnerabilita coperte | Assertion failures, overflow, unexpected inputs, transfer assertions e branching inatteso. |
| Limiti / minacce alla validita | Molti casi restano inconclusive/timeout; il confronto dipende dal supporto delle versioni Solidity e dal focus sugli assert. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

