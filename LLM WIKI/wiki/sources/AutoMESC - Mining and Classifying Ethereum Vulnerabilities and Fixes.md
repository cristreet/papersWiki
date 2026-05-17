---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/AutoMESC_Automatic_Framework_for_Mining_and_Classifying_Ethereum_Smart_Contract_Vulnerabilities_and_Their_Fixes.pdf"
pages: 8
concepts:
  - "Smart contract vulnerability datasets"
  - "Smart contract repair"
  - "Smart contract vulnerability detection"
---

# AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes

## Sintesi

Framework automatico per raccogliere vulnerabilita e fix di smart contract Ethereum da GitHub e CVE/NVD, classificandoli con tool esistenti.

## Contributo principale

- Risponde alla mancanza di dataset aperti con vulnerabilita e fix.
- Usa sette tool di sicurezza smart contract per classificare e labelizzare i casi raccolti.
- Colleziona metadati utili per ricerca data-driven e confronto tra dataset.

## Metodo / approccio

- Dataset mining
- Tool-based labeling
- CVE/NVD mining

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Smart contract vulnerability datasets]]
- [[Smart contract repair]]
- [[Smart contract vulnerability detection]]

## Evidenza estratta automaticamente

- Pagine PDF: 8.
- Fonte grezza: `raw/papers/AutoMESC_Automatic_Framework_for_Mining_and_Classifying_Ethereum_Smart_Contract_Vulnerabilities_and_Their_Fixes.pdf`.
- Abstract rilevato: —Due to the risks associated with vulnerabilities in smart contracts, their security has gained signiﬁcant attention in recent years. However, there is a lack of open datasets on smart contract vulnerabilities and their ﬁxes that allows for data- driven research. Towards this end, we propose an automated framework for mining and classifying Ethereum’s smart contract vulnerabilities and their corresponding ﬁxes from GitHub and from the Common Vulnerabilities and Exposures (CVE) records in the National Vulnerability Database. We implemented the proposed method in a fully automated framework, which we call AutoMESC. AutoMESC uses seven of the most well-known smart contract security tools to classify and label the collected vulnerabilities based on vulnerability types. Furthermore, it collects metadata that can be used in data-intensive smart...
- Conclusione rilevata: . B. Relevance In terms of heterogeneity, we have analyzed the source of data, the number of tools used to label the data, supported vulnerability types, supported languages, and if CWE classiﬁ- cation is supported. All datasets are heterogeneous, where (i) the data were collected from at least two data sources, or (ii) they support multiple vulnerabilities. However, all the existing datasets only support the Solidity programming language, and not all of them support CWE classiﬁcation. The amount of data is determined based on the size of the dataset, the size of labeled data, and the number of attributes for each dataset. Some of these datas...

## Domande aperte

- Quanto sono affidabili le label prodotte da tool automatici?
- I fix raccolti permettono studi causali su pattern di patch?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | dataset mining |
| Dataset / corpus | GitHub, CVE/NVD e dataset esistenti; raccoglie vulnerabilita e fix Ethereum. |
| Metriche | Dimensione, eterogeneita, tipi vulnerabilita, supporto CWE, presenza fix e metadati. |
| Baseline / confronti | Sette tool: Osiris, Slither, SmartCheck, Solhint, Honeybadger, Mythril, Maian. |
| Vulnerabilita coperte | Vulnerabilita Ethereum classificate da tool e CVE/fix. |
| Limiti / minacce alla validita | Label tool-based potenzialmente rumorose; supporto principalmente Solidity; non tutti i dataset supportano CWE. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

