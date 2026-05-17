---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/Enhancing Smart-Contract Security through Machine Learning A Survey of Approaches and Techniques.pdf"
pages: 28
concepts:
  - "Smart contract security surveys"
  - "Machine learning for smart contract security"
  - "Smart contract vulnerability detection"
---

# Survey - Machine Learning for Smart Contract Security

## Sintesi

Survey completa su tecniche machine learning per la detection di vulnerabilita smart contract, con tassonomia di vulnerabilita, tool e approcci ML.

## Contributo principale

- Colma un gap di review specifiche sul machine learning applicato alla sicurezza smart contract.
- Discute vulnerabilita comuni e strumenti di detection formalizzati.
- Raccoglie e confronta approcci ML-based per smart contract vulnerability detection.

## Metodo / approccio

- Survey
- Machine learning taxonomy

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Smart contract security surveys]]
- [[Machine learning for smart contract security]]
- [[Smart contract vulnerability detection]]

## Evidenza estratta automaticamente

- Pagine PDF: 28.
- Fonte grezza: `raw/papers/Enhancing Smart-Contract Security through Machine Learning A Survey of Approaches and Techniques.pdf`.
- Abstract rilevato: As blockchain technology continues to advance, smart contracts, a core component, have increasingly garnered widespread attention. Nevertheless, security concerns associated with smart contracts have become more prominent. Although machine-learning techniques have demonstrated potential in the ﬁeld of smart-contract security detection, there is still a lack of comprehensive review studies. To address this research gap, this paper innovatively presents a comprehensive investigation of smart-contract vulnerability detection based on machine learning. First, we elucidate common types of smart-contract vulnerabilities and the background of formalized vulnerability detection tools. Subsequently, we conduct an in-depth study and analysis of machine-learning techniques. Next, we collect, screen, and comparatively analyze existing machine-learnin...
- Conclusione rilevata: Non ancora estratta pulitamente nella prima passata.

## Domande aperte

- Quali linee ML emergono come piu mature: graph, sequence, opcode, source-code LMs?
- Quali problemi di dataset leakage o generalizzazione vengono evidenziati?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | survey |
| Dataset / corpus | Letteratura su ML per smart contract vulnerability detection. |
| Metriche | Non benchmark primario; confronta famiglie ML e trade-off. |
| Baseline / confronti | Raccoglie tool tradizionali e ML-based, inclusi Oyente, SmartCheck, Securify, Slither, ContractFuzzer. |
| Vulnerabilita coperte | Reentrancy, access control, arithmetic, timestamp, gas/DoS e altre classi comuni. |
| Limiti / minacce alla validita | Fonte secondaria; utile per tassonomia, ma non sostituisce verifica sui paper primari. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

