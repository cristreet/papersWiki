---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/A_New_Smart_Contract_Anomaly_Detection_Method_by_Fusing_Opcode_and_Source_Code_Features_for_Blockchain_Services.pdf"
pages: 15
concepts:
  - "Smart contract vulnerability detection"
  - "Machine learning for smart contract security"
  - "Feature representations for smart contracts"
---

# Fusing Opcode and Source Code Features for Smart Contract Anomaly Detection

## Sintesi

Metodo ML che combina n-grammi di opcode e feature semantiche dal source code con CodeBERT per rilevare anomalie/vulnerabilita.

## Contributo principale

- Estrae 2-gram dagli opcode e token feature dal source code tramite CodeBERT.
- Fonde feature multilivello e valuta diversi classificatori ML.
- La fusione aiuta vari modelli, ma puo peggiorare KNN per effetto della dimensionalita.

## Metodo / approccio

- Opcode n-grams
- CodeBERT
- Feature fusion
- Random forest

## Vulnerabilita menzionate

- Non ancora estratte in dettaglio dalla prima passata.

## Collegamenti concettuali

- [[Smart contract vulnerability detection]]
- [[Machine learning for smart contract security]]
- [[Feature representations for smart contracts]]

## Evidenza estratta automaticamente

- Pagine PDF: 15.
- Fonte grezza: `raw/papers/A_New_Smart_Contract_Anomaly_Detection_Method_by_Fusing_Opcode_and_Source_Code_Features_for_Blockchain_Services.pdf`.
- Abstract rilevato: —Digital assets involved in smart contracts are on the rise. Security vulnerabilities in smart contracts have resulted in signiﬁcant losses for the blockchain community. Existing smart contract vulnerability detection techniques have been typically single-purposed and focused only on the source code or opcode of contracts. This paper presents a new smart contract vulner- ability detection method, which extracts features from different levels of smart contracts to train machine learning models for effective detection of vulnerabilities. Speciﬁcally, we propose to extract 2-gram features from the opcodes of smart contracts and token features from the source code using a pre-trained CodeBERT model, thereby capturing the semantic information of smart contracts at different levels. The 2-gram and token features are separately aggregated and th...
- Conclusione rilevata: drawn is that the RF model with the input of fused features provides an effective smart contract vulnerability detection tool. It is interesting to note that the fusion of different features does not beneﬁt the classiﬁcation result of the KNN model, while beneﬁting all other models. The reason is that by fus- ing the different features into a vector, the dimension of the feature vector increases substantially. However, the KNN clas- siﬁes the samples based on the distance between the feature vectors. As a result, the increased dimension of the feature vec- tors leads to increased distances among different contracts and increased dispersion of...

## Domande aperte

- La fusione migliora robustezza cross-dataset o solo performance intra-dataset?
- Quanto dipende dalla disponibilita simultanea di source code e bytecode?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | ML feature fusion |
| Dataset / corpus | Ethereum dataset annotato con Slither, Oyente e DefectChecker; tre vulnerabilita considerate. |
| Metriche | Accuracy, precision, recall, F1, macro-F1, mAP, ROC/AUC e detection time; macro-F1/mAP RF fused riportati alti. |
| Baseline / confronti | KNN, SVM, CNN, RF, MLP; confronto anche con Slither/Oyente/DefectChecker e approcci state-of-the-art. |
| Vulnerabilita coperte | Reentrancy, timestamp dependence, transaction-ordering dependence. |
| Limiti / minacce alla validita | Dipende dalla qualita delle label prodotte da tool esistenti; KNN soffre l'aumento dimensionale delle feature fuse. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

