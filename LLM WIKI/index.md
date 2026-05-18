# Index

Catalogo contenutistico del wiki. L'agente legge questo file all'inizio di ogni query per orientarsi.

## Mappe

- [[Catalogo tool smart contract security]] - Export Excel dei tool/framework citati nel corpus paper smart contract security, con metadati su open source, link, anno, update e linguaggio.
- [[Tassonomia vulnerabilita smart contract]] - Classi di vulnerabilita ricorrenti nel corpus e relazione con SWC/DASP.
- [[Lint wiki - 2026-05-18]] - Report della manutenzione lint: eccezioni operative, link, stati pagina e pulizia estrazioni PDF rumorose.
- [[Metriche e baseline nei detector ML per smart contract]] - Normalizzazione delle metriche e dei baseline usati dai paper.
- [[Dataset per smart contract vulnerability detection]] - Mappa dei dataset, fonti di label e rischi di replicabilita nel corpus.
- [[Matrice comparativa dei paper smart contract security]] - Seconda passata comparativa sui 20 paper: contributo, dataset, metriche, baseline, vulnerabilita e limiti.
- [[Home]] - Porta d'ingresso al vault.
- [[Smart Contract Security Papers]] - Mappa del corpus iniziale di 20 paper su sicurezza, detection, verifica, fuzzing, repair e dataset per smart contract.

## Fonti

- [[LLM Wiki - File di idee]] - Fonte iniziale che definisce il pattern LLM Wiki: raw sources, wiki mantenuto dall'agente, schema operativo, ingest, query, lint, indice e log.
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

## Concetti

- [[LLM Wiki]] - Pattern per costruire una knowledge base personale in cui l'agente mantiene un wiki persistente sopra fonti grezze.
- [[Wiki persistente]] - Differenza centrale rispetto al RAG: la sintesi viene compilata e mantenuta nel tempo invece di essere riscoperta a ogni domanda.
- [[Smart contract vulnerability detection]] - Rilevamento di vulnerabilita negli smart contract tramite analisi statica, dinamica, fuzzing, verifica formale o modelli ML/DL.
- [[Machine learning for smart contract security]] - Uso di modelli supervisionati, semi-supervisionati, deep learning, language model e graph model per classificare o predire vulnerabilita.
- [[Feature representations for smart contracts]] - Modi di rappresentare codice o bytecode smart contract per analisi automatica: AST, CFG, data-flow, opcode n-grams, graph, embedding testuali e CodeBERT.
- [[Smart contract verification]] - Famiglia di approcci che cercano garanzie piu formali o sistematiche sulle proprieta dei contratti: model checking, symbolic execution, CHC e tool di verifica.
- [[Formal methods for smart contracts]] - Applicazione di metodi formali come invarianti, CHC, symbolic execution e model checking per dimostrare o confutare proprieta di smart contract.
- [[Smart contract fuzzing]] - Tecniche di generazione automatica di input e transazioni per esplorare comportamenti di contratti e scoprire bug, spesso combinate con symbolic execution o genetic algorithms.
- [[Smart contract repair]] - Tecniche per correggere, mitigare o aggirare vulnerabilita in smart contract, inclusi fix off-chain, patch on-chain e dataset di vulnerabilita-fix.
- [[Smart contract vulnerability datasets]] - Raccolte di contratti vulnerabili, etichette, fix e metadati usate per addestrare, valutare e confrontare detector e tool.
- [[Smart contract security surveys]] - Survey e systematic literature review che organizzano vulnerabilita, strumenti, dataset, tecniche di detection, repair e trend di ricerca.
- [[Evaluation of smart contract tools]] - Valutazione empirica di tool, benchmark, mutation analysis, fault injection, falsi positivi, falsi negativi, copertura e costo operativo.
- [[Mutation analysis for smart contracts]] - Uso di mutanti artificiali del codice per misurare la capacita delle test suite di individuare difetti nei contratti.

## Workflow

- [[Ingest]] - Procedura per acquisire una nuova fonte e propagarne gli effetti nel wiki.
- [[Query]] - Procedura per rispondere usando il wiki e salvare le risposte importanti.
- [[Lint]] - Procedura periodica per controllare salute, coerenza, link e lacune del wiki.

## Template

- [[Source summary template]] - Struttura riusabile per schede fonte.
- [[Concept template]] - Struttura riusabile per pagine concetto.
- [[Question template]] - Struttura riusabile per risposte salvate.

## Entita'

- Nessuna entita' dedicata ancora presente.

## Query salvate

- Nessuna query salvata ancora presente.

## Prossime pagine candidate

- `Matrice comparativa dei paper smart contract security`
- `Dataset per smart contract vulnerability detection`
- `Metriche e baseline nei detector ML per smart contract`
- `Tassonomia vulnerabilita smart contract`
- `RAG vs LLM Wiki`
