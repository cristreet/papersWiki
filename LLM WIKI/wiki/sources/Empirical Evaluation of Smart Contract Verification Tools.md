---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/An_Empirical_Evaluation_of_the_Effectiveness_of_Smart_Contract_Verification_Tools.pdf"
pages: 10
concepts:
  - "Smart contract verification"
  - "Evaluation of smart contract tools"
---

# Empirical Evaluation of Smart Contract Verification Tools

## Sintesi

Valutazione empirica dell efficacia di tool di verifica smart contract, motivata dal costo di contratti vulnerabili immutabili una volta deployati.

## Contributo principale

- Usa una prospettiva empirica sui tool esistenti, invece di proporre solo un nuovo detector.
- Evidenzia il bisogno di conoscere efficacia reale, falsi positivi e falsi negativi.
- Rilevante come paper di benchmark per confrontare tool del corpus.

## Metodo / approccio

- Empirical evaluation
- Fault injection

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Smart contract verification]]
- [[Evaluation of smart contract tools]]

## Evidenza estratta automaticamente

- Pagine PDF: 10.
- Fonte grezza: `raw/papers/An_Empirical_Evaluation_of_the_Effectiveness_of_Smart_Contract_Verification_Tools.pdf`.
- Abstract rilevato: —Blockchain has become popular due to its use in cryptocurrencies and potential to support different business- critical services (e.g., ﬁnancial services, retail). The smart contract is at the center of blockchain systems and is a coded speciﬁcation of an agreement between interacting partners in a transaction. Like other software artifacts, smart contracts are prone to carry residual faults. As many contracts are being used to handle ﬁnancial transactions, huge losses may occur if a vulnerability is exploited. Also, a faulty contract cannot be corrected once it has been deployed on the blockchain, it can only be terminated and a new one must be deployed, which aggravates the cost of deploying contracts with faults and marks the reputation of the provider . Smart contract veriﬁcation tools have been emerging, but limited knowledge is avai...
- Conclusione rilevata: Non ancora estratta pulitamente nella prima passata.

## Domande aperte

- Quali tool sono valutati e con quali classi di vulnerabilita?
- Il benchmark resta compatibile con tool moderni post-pubblicazione?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | tool evaluation |
| Dataset / corpus | Dataset di contratti da fonti multiple con difetti noti; usa gruppi di contratti e difetti/fault injection. |
| Metriche | Recall, precision, F-measure, falsi positivi e falsi negativi. |
| Baseline / confronti | Mythril, Securify2, Slither. |
| Vulnerabilita coperte | Difetti DASP/SWC e classi di vulnerabilita/fault nei contratti valutati. |
| Limiti / minacce alla validita | Mostra trade-off forte: recall piu alta puo generare molti alert/falsi positivi; risultati legati al dataset scelto. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

