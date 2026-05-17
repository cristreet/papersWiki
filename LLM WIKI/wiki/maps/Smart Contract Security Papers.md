---
type: map
created: 2026-05-15
updated: 2026-05-17
status: seed
tags:
  - smart-contract-security
  - papers
---

# Smart Contract Security Papers

## Sintesi del corpus

Il corpus iniziale contiene 20 paper su sicurezza degli smart contract. La maggioranza riguarda vulnerability detection con machine learning o deep learning; il resto copre verifica formale, fuzzing, repair, dataset, mutation analysis e survey sistematiche.

## Cluster tematici

- [[Machine learning for smart contract security]]: modelli CNN, RNN/GRU, BERT, CodeBERT, GNN, ensemble e KNN su rappresentazioni del codice.
- [[Feature representations for smart contracts]]: AST, data-flow, opcode n-grams, information graph, embedding testuali e rappresentazioni a grafo.
- [[Smart contract verification]] e [[Formal methods for smart contracts]]: CHC, direct modeling, symbolic execution, invariant analysis e valutazioni empiriche dei tool.
- [[Smart contract fuzzing]]: fuzzing ibrido data-dependency-aware.
- [[Smart contract repair]]: patching on-chain e mining di fix.
- [[Smart contract vulnerability datasets]]: raccolta, labeling, dataset leakage e scarsita di dati etichettati.
- [[Smart contract security surveys]]: survey e SLR che organizzano campo, tool, vulnerabilita e gap.

## Paper acquisiti

- [[SCVDIE-ENSEMBLE - Information Graph and Ensemble Learning for Vulnerability Detection]] - Ensemble di reti neurali e information graph per predire vulnerabilita nei contratti Ethereum, con attenzione al problema dei dataset piccoli.
- [[Solicitous - Direct Modeling for Smart Contract Verification]] - Approccio di verifica formale per Solidity basato su direct modeling e vincoli Horn, pensato per evitare passaggi intermedi che introducono imprecisione.
- [[Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair]] - Survey ampia su vulnerabilita degli smart contract, fonti dati, rilevamento, injection, difesa e riparazione.
- [[SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology]] - Revisione sistematica della letteratura 2016-2021 per individuare vulnerabilita e tecnologie smart contract poco studiate, dataset usati e confronto tra tool.
- [[Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis]] - Metodo specifico per rilevare difetti di scarsita negli asset digitali blockchain usando invarianti di trasferimento e swap.
- [[Fusing Opcode and Source Code Features for Smart Contract Anomaly Detection]] - Metodo ML che combina n-grammi di opcode e feature semantiche dal source code con CodeBERT per rilevare anomalie/vulnerabilita.
- [[Empirical Evaluation of Smart Contract Verification Tools]] - Valutazione empirica dell efficacia di tool di verifica smart contract, motivata dal costo di contratti vulnerabili immutabili una volta deployati.
- [[Aroc - Automatic Repair Framework for On-Chain Smart Contracts]] - Framework di riparazione on-chain che protegge contratti gia deployati generando patch contract che bloccano transazioni malevole.
- [[ASSBert - Active and Semi-Supervised BERT for Vulnerability Detection]] - Framework che combina active learning, semi-supervised learning e BERT per ridurre il bisogno di dati etichettati nella detection di vulnerabilita.
- [[AMA Tool - Automated Mutation Analysis for Smart Contracts]] - Approccio di mutation analysis per valutare la qualita delle test suite di smart contract, con generazione e ottimizzazione tramite GA e machine learning.
- [[Deep Learning Models for Detecting Smart Contract Vulnerabilities]] - Paper applicativo che usa modelli deep learning per classificare vulnerabilita come reentrancy, tx.origin e denial of service.
- [[AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes]] - Framework automatico per raccogliere vulnerabilita e fix di smart contract Ethereum da GitHub e CVE/NVD, classificandoli con tool esistenti.
- [[CBGRU - Hybrid CNN and BiGRU Model for Vulnerability Detection]] - Modello deep learning ibrido che combina Word2Vec, FastText, CNN e BiGRU per classificare vulnerabilita negli smart contract.
- [[CodeNet - Code-Targeted CNN for Smart Contract Vulnerability Detection]] - Architettura CNN mirata al codice per rilevare vulnerabilita evitando di perdere semantica e contesto nella trasformazione ingenua dei contratti in immagini.
- [[Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection]] - Metodo che combina graph neural networks e conoscenza esperta per rilevare vulnerabilita, cercando di superare la rigidita delle regole manuali.
- [[ConFuzzius - Data Dependency-Aware Hybrid Fuzzer for Smart Contracts]] - Fuzzer ibrido per smart contract che usa analisi delle dipendenze dati, genetic algorithm e symbolic execution per trovare bug profondi.
- [[Data Flow and Attention Mechanism for Smart Contract Vulnerability Detection]] - Framework che trasforma codice smart contract in data flow da AST e usa attention mechanism per rilevare vulnerabilita con alta recall.
- [[Survey - Machine Learning for Smart Contract Security]] - Survey completa su tecniche machine learning per la detection di vulnerabilita smart contract, con tassonomia di vulnerabilita, tool e approcci ML.
- [[Xu 2021 - AST Similarity and KNN for Smart Contract Vulnerability Analysis]] - Modello ML basato su similarita strutturale tra AST per rilevare otto tipi di vulnerabilita Solidity con KNN.
- [[Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts]] - Systematic literature review sugli approcci per rilevare bug funzionali e vulnerabilita di sicurezza negli smart contract.

## Lettura trasversale iniziale

- Tema dominante: passaggio da regole esperte e tool statici verso modelli data-driven, con forte dipendenza da dataset e rappresentazioni del codice.
- Tensione ricorrente: accuratezza dichiarata vs generalizzazione reale, soprattutto quando dataset, split, labeling e baseline non sono omogenei.
- Area complementare: verifica formale e fuzzing cercano garanzie o copertura piu sistematiche rispetto alla pura classificazione ML.
- Area applicativa critica: repair e dataset di fix sono meno numerosi ma importanti per passare dalla detection all azione.

## Prossime acquisizioni profonde consigliate

1. Estrarre per ogni paper dataset, metriche, baseline e vulnerabilita supportate.
2. Creare una matrice comparativa ML/DL vs formal verification vs fuzzing vs repair.
3. Separare paper survey da paper metodo, per evitare di pesare allo stesso modo evidenza primaria e secondaria.
4. Verificare disponibilita di codice e dataset per i paper piu promettenti.


## Seconda passata

- Aggiunta [[Matrice comparativa dei paper smart contract security]].
- Aggiunta [[Dataset per smart contract vulnerability detection]].
- Aggiunta [[Metriche e baseline nei detector ML per smart contract]].
- Aggiunta [[Tassonomia vulnerabilita smart contract]].
- Aggiornate le 20 schede paper con dataset/corpus, metriche, baseline, vulnerabilita e limiti.
