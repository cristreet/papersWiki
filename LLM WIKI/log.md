# Log

Registro cronologico append-only del vault. Ogni voce usa un prefisso stabile: `## [YYYY-MM-DD] tipo | Titolo`.

## [2026-05-15] setup | Inizializzazione LLM Wiki

- Creato `Agent.md` come schema operativo del vault.
- Creato `AGENTS.md` nel workspace per indirizzare Codex verso lo schema del vault.
- Create le cartelle `raw/`, `wiki/`, `sources/`, `concepts/`, `entities/`, `workflows/`, `questions/`, `maps/`, `templates/` e `assets/`.
- Creati `Home.md`, `index.md`, `log.md` e i template base.

## [2026-05-15] ingest | LLM Wiki - File di idee

- Salvata la fonte grezza in `raw/sources/2026-05-15 - LLM Wiki - File di idee.md`.
- Creata la scheda fonte [[LLM Wiki - File di idee]].
- Create le pagine concetto [[LLM Wiki]] e [[Wiki persistente]].
- Creati i workflow [[Ingest]], [[Query]] e [[Lint]].
- Aggiornato [[index]].

## [2026-05-15] ingest | Corpus paper smart contract security

- Acquisiti 20 PDF da `raw/papers/`.
- Create 20 schede fonte in `wiki/sources/` con sintesi, metodo, collegamenti concettuali, evidenza estratta e domande aperte.
- Creata la mappa [[Smart Contract Security Papers]].
- Create pagine concetto per detection, machine learning, feature representation, verification, formal methods, fuzzing, repair, dataset, survey, evaluation e mutation analysis.
- Aggiornato [[index]] e collegata la mappa da [[Home]].
- Aggiornato [[Agent]] per dichiarare `raw/papers/` come cartella ufficiale di paper immutabili.
- Stato: prima passata seed completata; seconda passata consigliata su dataset, metriche, baseline e minacce alla validita.

## [2026-05-17] ingest | Seconda passata corpus smart contract security

- Estratto testo completo dei 20 PDF in cache temporanea `tmp/pdfs/fulltext/`.
- Aggiornate le 20 schede paper con sezione `Seconda passata - valutazione sperimentale`.
- Create le mappe [[Matrice comparativa dei paper smart contract security]], [[Dataset per smart contract vulnerability detection]], [[Metriche e baseline nei detector ML per smart contract]] e [[Tassonomia vulnerabilita smart contract]].
- Aggiornata [[Smart Contract Security Papers]] con i risultati della seconda passata.
- Aggiornato [[index]].
- Stato: corpus ora interrogabile per confronto metodologico; restano da fare letture ultra-dettagliate delle tabelle numeriche per alcuni paper con estrazione PDF rumorosa.

## [2026-05-18] query | Catalogo tool smart contract security

- Creato l'export Excel `wiki/maps/tool_corpus_smart_contract_security.xlsx` con 102 tool/framework/resource citati nel corpus paper smart contract security.
- Creato [[Catalogo tool smart contract security]] come mappa di accompagnamento e collegamento all'artefatto.
- Arricchiti i metadati verificabili da 59 repository GitHub pubblici per `Last Update` e `Source Language`; i campi non verificabili restano `Non documentato`.
- Aggiornato [[index]].

## [2026-05-18] lint | Controllo salute wiki

- Eseguita ricognizione su pagine non indicizzate, link rotti, placeholder, file plugin e stati delle pagine.
- Registrate eccezioni operative nel workflow [[Lint]] per `.obsidian/`, placeholder dei template e fonti raw.
- Creato il report [[Lint wiki - 2026-05-18]].
- Normalizzate estrazioni PDF rumorose in [[Solicitous - Direct Modeling for Smart Contract Verification]], [[Fusing Opcode and Source Code Features for Smart Contract Anomaly Detection]] e [[Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection]].
- Promossi a `active` i concetti principali del corpus smart contract security maturati dopo la seconda passata.
- Aggiornato [[index]].

## [2026-05-18] query | Aggiornamento catalogo tool smart contract security

- Aggiornato `wiki/maps/tool_corpus_smart_contract_security.xlsx` aggiungendo le colonne `Paper Title` e `Paper MD Link`.
- Aggiornata [[Catalogo tool smart contract security]] per documentare la nuova struttura dell'export.
- Verificato che l'Excel resti valido e contenga 102 righe dati.
