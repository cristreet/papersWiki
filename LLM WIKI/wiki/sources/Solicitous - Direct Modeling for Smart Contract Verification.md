---
type: source-summary
created: 2026-05-15
updated: 2026-05-18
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

## Evidenza normalizzata

- Pagine PDF: 28.
- Fonte grezza: `raw/papers/A Solicitous Approach to Smart Contract Verification.pdf`.
- Abstract: il paper motiva la verifica formale dei contratti Solidity perche' gestiscono asset rilevanti, sono immutabili dopo il deploy e hanno codice pubblico; sostiene che le specificita' di Solidity rendono insufficienti le tecniche simboliche generiche senza un modello semantico dedicato.
- Conclusione: Solicitous propone direct modeling verso CHC per rappresentare direttamente semantica Solidity, generare invarianti sicuri e controesempi, e sfruttare solver CHC nel motore di model checking.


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
