from pathlib import Path

root = Path("LLM WIKI")
today = "2026-05-17"

rows = [
    {
        "title": "SCVDIE-ENSEMBLE - Information Graph and Ensemble Learning for Vulnerability Detection",
        "kind": "ML/DL detector",
        "dataset": "Dataset self-built con 7 tipi di vulnerabilita; il paper cita 11,667 contratti per il training completo e valuta anche l'effetto di dataset piu piccoli.",
        "metrics": "RMSE, accuracy, precision, recall, F1, prediction accuracy; F1 medio riportato 97.57% e prediction accuracy 97.42%.",
        "baseline": "Oyente, Mythril, Securify; varianti CNN/Transformer e modelli neurali singoli.",
        "vulns": "Sette tipi di vulnerabilita, non tutti normalizzati nella prima estrazione; focus contract-level.",
        "limits": "Dataset costruito dagli autori; resta da verificare disponibilita, leakage, split e comparabilita cross-dataset.",
    },
    {
        "title": "Solicitous - Direct Modeling for Smart Contract Verification",
        "kind": "formal verification",
        "dataset": "22,446 contratti real-world Ethereum con assert, 33,197 proprieta; contratti deployati in un periodo di 27 mesi.",
        "metrics": "Numero di contratti safe/unsafe/inconclusive/timeout; runtime con timeout a 60s.",
        "baseline": "Solc-Verify, VeriSol, Mythril.",
        "vulns": "Assertion failures, overflow, unexpected inputs, transfer assertions e branching inatteso.",
        "limits": "Molti casi restano inconclusive/timeout; il confronto dipende dal supporto delle versioni Solidity e dal focus sugli assert.",
    },
    {
        "title": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
        "kind": "survey",
        "dataset": "Fonti e letteratura su vulnerabilities, data sources, detection, injection, defense e repair.",
        "metrics": "Non applicabile come benchmark primario.",
        "baseline": "Non applicabile; utile come tassonomia e mappa del campo.",
        "vulns": "Livelli language, virtual machine e blockchain.",
        "limits": "Fonte secondaria: va usata per orientamento, non come evidenza sperimentale primaria.",
    },
    {
        "title": "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology",
        "kind": "SLR",
        "dataset": "Letteratura 2016-2021; confronta vulnerabilita, tool e dataset usati nei lavori precedenti.",
        "metrics": "Falsi positivi, falsi negativi e caratteristiche dei tool come dimensioni di confronto.",
        "baseline": "Tool analysis comparativa; non un nuovo detector.",
        "vulns": "Vulnerabilita sottostudiate e gap rispetto agli strumenti disponibili.",
        "limits": "Copertura temporale limitata al periodo 2016-2021; richiede aggiornamento con lavori successivi.",
    },
    {
        "title": "Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis",
        "kind": "invariant + fuzzing",
        "dataset": "Due dataset: real-world scarcity defects e ManuInject con 19 contratti tipici e 22 difetti iniettati.",
        "metrics": "Precision e recall; ConFuzzius-BI migliora ConFuzzius, con alta precisione ma recall limitata.",
        "baseline": "ConFuzzius.",
        "vulns": "Otto scarcity defects in tre categorie; transfer invariant e swap invariant.",
        "limits": "Recall dipende dalla capacita del fuzzing di triggerare il difetto; dominio ristretto a digital asset/scarcity.",
    },
    {
        "title": "Fusing Opcode and Source Code Features for Smart Contract Anomaly Detection",
        "kind": "ML feature fusion",
        "dataset": "Ethereum dataset annotato con Slither, Oyente e DefectChecker; tre vulnerabilita considerate.",
        "metrics": "Accuracy, precision, recall, F1, macro-F1, mAP, ROC/AUC e detection time; macro-F1/mAP RF fused riportati alti.",
        "baseline": "KNN, SVM, CNN, RF, MLP; confronto anche con Slither/Oyente/DefectChecker e approcci state-of-the-art.",
        "vulns": "Reentrancy, timestamp dependence, transaction-ordering dependence.",
        "limits": "Dipende dalla qualita delle label prodotte da tool esistenti; KNN soffre l'aumento dimensionale delle feature fuse.",
    },
    {
        "title": "Empirical Evaluation of Smart Contract Verification Tools",
        "kind": "tool evaluation",
        "dataset": "Dataset di contratti da fonti multiple con difetti noti; usa gruppi di contratti e difetti/fault injection.",
        "metrics": "Recall, precision, F-measure, falsi positivi e falsi negativi.",
        "baseline": "Mythril, Securify2, Slither.",
        "vulns": "Difetti DASP/SWC e classi di vulnerabilita/fault nei contratti valutati.",
        "limits": "Mostra trade-off forte: recall piu alta puo generare molti alert/falsi positivi; risultati legati al dataset scelto.",
    },
    {
        "title": "Aroc - Automatic Repair Framework for On-Chain Smart Contracts",
        "kind": "repair",
        "dataset": "Quattro famiglie di dataset, inclusi SmartBugs, EVMPatch, ContractGuard e casi CVE/real-life.",
        "metrics": "Patching ratio, recall, false alarms, deployment/runtime overhead, gas, code size, time/storage overhead.",
        "baseline": "ContractGuard ed EVMPatch.",
        "vulns": "Reentrancy, arithmetic bugs, unchecked low-level calls.",
        "limits": "Non ripara tutti i contratti; limiti su cross-function reentrancy, binding patch/contratto e casi dove l'attacco non e riproducibile.",
    },
    {
        "title": "ASSBert - Active and Semi-Supervised BERT for Vulnerability Detection",
        "kind": "semi-supervised ML",
        "dataset": "Benchmark con 6 vulnerability datasets costruiti da SmartBugs, SoliAudit-benchmark e unlabeled sol files; labeling anche tramite Oyente e SmartCheck.",
        "metrics": "Accuracy, precision, recall; valutazione con percentuali diverse di dati etichettati.",
        "baseline": "BERT e deep learning tradizionale; strategie di sampling alternative.",
        "vulns": "Sei vulnerabilita derivate da DASP Top 10.",
        "limits": "Label rumorose se prodotte da tool automatici; pseudo-labeling puo propagare errori.",
    },
    {
        "title": "AMA Tool - Automated Mutation Analysis for Smart Contracts",
        "kind": "mutation analysis",
        "dataset": "Smart contract test suites e mutanti generati; dettagli dataset da approfondire ulteriormente.",
        "metrics": "Recall, tempo, confronto tra tool/metodi di generazione.",
        "baseline": "Approcci/tool di mutation testing esistenti e configurazioni GA/ML.",
        "vulns": "Non centrato su una singola vulnerabilita; valuta la forza dei test rispetto a mutanti.",
        "limits": "Estrazione PDF rumorosa; seconda passata segnala bisogno di lettura manuale di tabelle e operatori di mutazione.",
    },
    {
        "title": "Deep Learning Models for Detecting Smart Contract Vulnerabilities",
        "kind": "DL classifier",
        "dataset": "Dataset generati da source code/AST; programmi e dataset dichiarati disponibili su GitHub.",
        "metrics": "Accuracy per classificazione binaria, multiclass e multilabel.",
        "baseline": "Confronto narrativo con Mythril, Oyente e Securify.",
        "vulns": "Reentrancy, tx.origin, Denial of Service.",
        "limits": "Il paper stesso indica dataset piccolo e stesso dataset usato per training/testing nella fase corrente; rischio alto di sovrastima.",
    },
    {
        "title": "AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes",
        "kind": "dataset mining",
        "dataset": "GitHub, CVE/NVD e dataset esistenti; raccoglie vulnerabilita e fix Ethereum.",
        "metrics": "Dimensione, eterogeneita, tipi vulnerabilita, supporto CWE, presenza fix e metadati.",
        "baseline": "Sette tool: Osiris, Slither, SmartCheck, Solhint, Honeybadger, Mythril, Maian.",
        "vulns": "Vulnerabilita Ethereum classificate da tool e CVE/fix.",
        "limits": "Label tool-based potenzialmente rumorose; supporto principalmente Solidity; non tutti i dataset supportano CWE.",
    },
    {
        "title": "CBGRU - Hybrid CNN and BiGRU Model for Vulnerability Detection",
        "kind": "DL classifier",
        "dataset": "Dataset etichettato seguendo Durieux et al.; tratta un file .sol come smart contract.",
        "metrics": "Accuracy, precision, recall, F1 e confronto tra Word2Vec/FastText + CNN/BiGRU.",
        "baseline": "Varianti di embedding/modello e tool/approcci precedenti.",
        "vulns": "Detection binaria: presenza/assenza di vulnerabilita.",
        "limits": "Limite dichiarato: rileva se un contratto contiene una vulnerabilita, ma non identifica il tipo.",
    },
    {
        "title": "CodeNet - Code-Targeted CNN for Smart Contract Vulnerability Detection",
        "kind": "CNN detector",
        "dataset": "Dataset vulnerabile labelizzato con SolidiFI; benign dataset senza label vulnerabilita.",
        "metrics": "Accuracy, detection performance e detection time.",
        "baseline": "Tool state-of-the-art e metodi CNN/image-based.",
        "vulns": "Varie vulnerabilita Solidity iniettate/etichettate tramite SolidiFI.",
        "limits": "Per il benign dataset non esistono label, quindi alcune misure sono limitate; dipende da vulnerabilita iniettate.",
    },
    {
        "title": "Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection",
        "kind": "GNN + expert rules",
        "dataset": "Contratti/funzioni etichettati da esperti; focus function-level.",
        "metrics": "Performance di classificazione e confronto tra componenti GNN/expert knowledge.",
        "baseline": "GNN senza conoscenza esperta e approcci rule-based/learning precedenti.",
        "vulns": "Vulnerabilita catturabili da pattern esperti e rappresentazioni a grafo.",
        "limits": "Label esperte costose; il paper segnala attacchi/vulnerabilita non ancora rilevabili.",
    },
    {
        "title": "ConFuzzius - Data Dependency-Aware Hybrid Fuzzer for Smart Contracts",
        "kind": "hybrid fuzzing",
        "dataset": "Dataset per coverage e dataset di contratti vulnerabili; include piccoli/grandi contratti e casi noti.",
        "metrics": "Instruction coverage, true positives, false positives, vulnerabilita rilevate e tempo.",
        "baseline": "Oyente, Mythril, Manticore/M-Pro, ILF, sFuzz.",
        "vulns": "Assertion failure, integer overflow, reentrancy, transaction-order dependency, unhandled exception, unsafe delegatecall, leaking ether/ether locking.",
        "limits": "Coverage non implica automaticamente detection; symbolic execution ha costo, fuzzing puo convergere prematuramente.",
    },
    {
        "title": "Data Flow and Attention Mechanism for Smart Contract Vulnerability Detection",
        "kind": "DL attention/data-flow",
        "dataset": "Smart contract source trasformato in AST/data-flow; dettagli quantitativi da approfondire.",
        "metrics": "Recall enfatizzata come metrica chiave, piu accuracy/precision nei confronti ML.",
        "baseline": "Metodi ML-based precedenti.",
        "vulns": "Vulnerabilita smart contract rilevabili via source/data-flow.",
        "limits": "Dettagli dataset e split non ancora normalizzati; alta recall va bilanciata con falsi positivi.",
    },
    {
        "title": "Survey - Machine Learning for Smart Contract Security",
        "kind": "survey",
        "dataset": "Letteratura su ML per smart contract vulnerability detection.",
        "metrics": "Non benchmark primario; confronta famiglie ML e trade-off.",
        "baseline": "Raccoglie tool tradizionali e ML-based, inclusi Oyente, SmartCheck, Securify, Slither, ContractFuzzer.",
        "vulns": "Reentrancy, access control, arithmetic, timestamp, gas/DoS e altre classi comuni.",
        "limits": "Fonte secondaria; utile per tassonomia, ma non sostituisce verifica sui paper primari.",
    },
    {
        "title": "Xu 2021 - AST Similarity and KNN for Smart Contract Vulnerability Analysis",
        "kind": "ML classifier",
        "dataset": "SmartBugs-wilds / AST di smart contract etichettati.",
        "metrics": "Accuracy, recall e precision sopra il 90% secondo il paper.",
        "baseline": "Oyente e SmartCheck.",
        "vulns": "Reentrancy, arithmetic, access control, denial of service, unchecked low-level calls, bad randomness, front running.",
        "limits": "KNN su similarita AST puo essere fragile rispetto a nuovi stili di codice; label e generalizzazione vanno verificate.",
    },
    {
        "title": "Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts",
        "kind": "SLR",
        "dataset": "1,800 articoli iniziali, 68 studi primari selezionati; analisi di dataset/tool pubblici e baseline usate.",
        "metrics": "Reproducibility, disponibilita dataset/tool, copertura vulnerabilita, tecnologie, linguaggi e baseline.",
        "baseline": "Mappa baseline frequenti: Oyente, Securify, Mythril, ZEUS, Remix, SmartCheck, MAIAN, ContractFuzzer, Slither, ReGuard, KEVM.",
        "vulns": "Appendice SWC-100..SWC-136 e vulnerabilita non allineate al catalogo SWC.",
        "limits": "SLR soggetta a minacce di search/selection/labeling; osserva che solo circa meta dei paper usa dataset pubblici.",
    },
]


def replace_second_pass(text, block):
    marker = "## Seconda passata - valutazione sperimentale"
    if marker not in text:
        return text.rstrip() + "\n\n" + block + "\n"
    before, rest = text.split(marker, 1)
    next_heading = rest.find("\n## ")
    if next_heading == -1:
        return before.rstrip() + "\n\n" + block + "\n"
    return before.rstrip() + "\n\n" + block + rest[next_heading:]


for row in rows:
    path = root / "wiki" / "sources" / f"{row['title']}.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace("updated: 2026-05-15", f"updated: {today}")
    text = text.replace("status: seed", "status: active")
    block = f"""## Seconda passata - valutazione sperimentale ({today})

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | {row['kind']} |
| Dataset / corpus | {row['dataset']} |
| Metriche | {row['metrics']} |
| Baseline / confronti | {row['baseline']} |
| Vulnerabilita coperte | {row['vulns']} |
| Limiti / minacce alla validita | {row['limits']} |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].
"""
    path.write_text(replace_second_pass(text, block), encoding="utf-8")

maps = root / "wiki" / "maps"
maps.mkdir(parents=True, exist_ok=True)

matrix = [
    "---",
    "type: map",
    f"created: {today}",
    f"updated: {today}",
    "status: active",
    "tags:",
    "  - smart-contract-security",
    "  - comparison",
    "---\n",
    "# Matrice comparativa dei paper smart contract security\n",
    "Seconda passata del corpus. Questa matrice normalizza i paper per tipo di contributo, dataset, metriche, baseline, vulnerabilita e limiti.\n",
    "| Paper | Tipo | Dataset / corpus | Metriche | Baseline | Vulnerabilita | Limiti principali |",
    "|---|---|---|---|---|---|---|",
]
for row in rows:
    matrix.append(f"| [[{row['title']}]] | {row['kind']} | {row['dataset']} | {row['metrics']} | {row['baseline']} | {row['vulns']} | {row['limits']} |")
matrix += [
    "\n## Lettura sintetica\n",
    "- I paper ML/DL spesso riportano metriche alte, ma il nodo critico e la qualita delle label: molti dataset sono costruiti o validati con tool automatici che possono introdurre falsi positivi e falsi negativi.",
    "- Le survey e SLR sono fondamentali per tassonomia e gap, ma vanno separate dall'evidenza primaria quando si confrontano risultati.",
    "- Verification e fuzzing misurano proprieta diverse rispetto ai classifier ML: safe/unsafe/inconclusive, coverage, false positives e runtime non sono direttamente equivalenti ad accuracy/F1.",
    "- Repair e dataset mining sono il ponte dalla detection all'azione: meno numerosi, ma piu vicini a workflow pratici.",
]
(maps / "Matrice comparativa dei paper smart contract security.md").write_text("\n".join(matrix), encoding="utf-8")

datasets = [
    "---",
    "type: map",
    f"created: {today}",
    f"updated: {today}",
    "status: active",
    "tags:",
    "  - smart-contract-security",
    "  - datasets",
    "---\n",
    "# Dataset per smart contract vulnerability detection\n",
    "## Dataset e fonti ricorrenti\n",
    "- SmartBugs / SmartBugs-wild: ricorre in detector ML, fuzzing, repair e benchmark.",
    "- SoliAudit-benchmark: usato in ASSBert e citato come risorsa per vulnerabilita smart contract.",
    "- Etherscan / verified contracts: fonte ricorrente per contratti real-world.",
    "- GitHub: fonte per contratti, tool, dataset e fix.",
    "- CVE/NVD: usati soprattutto da AutoMESC per collegare vulnerabilita e fix.",
    "- SWC Registry e DASP Top 10: tassonomie/grounding per classi di vulnerabilita.",
    "- Dataset self-built: frequenti nei paper ML, spesso da trattare con cautela fino a verifica di split e disponibilita.\n",
    "## Rischi trasversali\n",
    "- Label rumorose quando sono generate da tool statici o simbolici usati come oracoli.",
    "- Dataset piccoli o costruiti ad hoc possono sovrastimare accuracy/F1.",
    "- Mancanza di benchmark universale condiviso per bug funzionali e security vulnerabilities.",
    "- Possibile leakage se contratti simili o duplicati finiscono in train e test.",
    "- Comparabilita bassa tra paper quando cambiano vulnerabilita target, granularita contract/function/line e metriche.\n",
    "## Paper collegati\n",
]
for row in rows:
    if any(k in row["dataset"].lower() for k in ["dataset", "corpus", "smartbugs", "etherscan", "github", "cve", "nvd", "contratti"]):
        datasets.append(f"- [[{row['title']}]] - {row['dataset']}")
(maps / "Dataset per smart contract vulnerability detection.md").write_text("\n".join(datasets), encoding="utf-8")

metrics = [
    "---",
    "type: map",
    f"created: {today}",
    f"updated: {today}",
    "status: active",
    "tags:",
    "  - smart-contract-security",
    "  - metrics",
    "---\n",
    "# Metriche e baseline nei detector ML per smart contract\n",
    "## Metriche ricorrenti\n",
    "- Accuracy: comune nei classifier, ma rischiosa con class imbalance.",
    "- Precision: utile quando i falsi positivi hanno costo operativo alto.",
    "- Recall: critica quando mancare una vulnerabilita e piu grave di produrre alert extra.",
    "- F1 / macro-F1: bilancia precision/recall e tratta classi multiple in modo piu simmetrico.",
    "- mAP / ROC-AUC: usate in alcuni lavori multi-vulnerabilita o ranking-like.",
    "- Coverage: centrale nel fuzzing, ma non equivale a detection.",
    "- Safe/unsafe/inconclusive/timeout: tipico della verifica formale.",
    "- Gas/runtime/storage overhead: centrale nei lavori di repair/on-chain protection.\n",
    "## Baseline ricorrenti\n",
    "- Oyente, Mythril, Securify/Securify2, Slither, SmartCheck, MAIAN, Manticore, ContractFuzzer, sFuzz, ILF.",
    "- Nei paper ML compaiono anche KNN, SVM, RF, MLP, CNN, BERT/CodeBERT, GNN e varianti neurali.\n",
    "## Regola pratica per leggere i risultati\n",
    "- Non confrontare direttamente F1 di un classifier con coverage di un fuzzer o percentuale di safe contracts di un verifier.",
    "- Prima di fidarsi di un numero alto, controllare dataset, split, label source, class imbalance, baseline e disponibilita del codice.\n",
]
(maps / "Metriche e baseline nei detector ML per smart contract.md").write_text("\n".join(metrics), encoding="utf-8")

taxonomy = [
    "---",
    "type: map",
    f"created: {today}",
    f"updated: {today}",
    "status: active",
    "tags:",
    "  - smart-contract-security",
    "  - vulnerabilities",
    "---\n",
    "# Tassonomia vulnerabilita smart contract\n",
    "## Classi ricorrenti nel corpus\n",
    "- Reentrancy / SWC-107.",
    "- Arithmetic overflow/underflow / SWC-101.",
    "- Access control e visibility issues / SWC-100, SWC-105, SWC-106, SWC-108.",
    "- Unchecked low-level calls / SWC-104.",
    "- Denial of Service e gas-related issues / SWC-113, SWC-126, SWC-128.",
    "- Timestamp dependence e block value misuse / SWC-116.",
    "- Transaction ordering dependence / front running / SWC-114.",
    "- Bad randomness / weak entropy.",
    "- Unsafe delegatecall / SWC-112.",
    "- Scarcity defects per blockchain digital assets: categoria domain-specific non perfettamente allineata a SWC.",
    "- Functional bugs oltre security bugs: evidenziati dalle SLR come area distinta ma collegata.\n",
    "## Osservazione trasversale\n",
    "Il corpus conferma un disallineamento tra tassonomie pratiche, SWC/DASP e vulnerabilita effettivamente targettate dagli strumenti. Alcune classi sono sovra-studiate, soprattutto reentrancy e arithmetic, mentre altre restano meno coperte o trattate come casi speciali.\n",
    "## Paper guida\n",
    "- [[Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts]]",
    "- [[Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair]]",
    "- [[SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology]]",
    "- [[Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis]]",
]
(maps / "Tassonomia vulnerabilita smart contract.md").write_text("\n".join(taxonomy), encoding="utf-8")

smart_map = maps / "Smart Contract Security Papers.md"
text = smart_map.read_text(encoding="utf-8")
text = text.replace("updated: 2026-05-15", f"updated: {today}")
if "## Seconda passata" not in text:
    text += f"""

## Seconda passata

- Aggiunta [[Matrice comparativa dei paper smart contract security]].
- Aggiunta [[Dataset per smart contract vulnerability detection]].
- Aggiunta [[Metriche e baseline nei detector ML per smart contract]].
- Aggiunta [[Tassonomia vulnerabilita smart contract]].
- Aggiornate le 20 schede paper con dataset/corpus, metriche, baseline, vulnerabilita e limiti.
"""
smart_map.write_text(text, encoding="utf-8")

index = root / "index.md"
idx = index.read_text(encoding="utf-8")
for line in [
    "- [[Matrice comparativa dei paper smart contract security]] - Seconda passata comparativa sui 20 paper: contributo, dataset, metriche, baseline, vulnerabilita e limiti.",
    "- [[Dataset per smart contract vulnerability detection]] - Mappa dei dataset, fonti di label e rischi di replicabilita nel corpus.",
    "- [[Metriche e baseline nei detector ML per smart contract]] - Normalizzazione delle metriche e dei baseline usati dai paper.",
    "- [[Tassonomia vulnerabilita smart contract]] - Classi di vulnerabilita ricorrenti nel corpus e relazione con SWC/DASP.",
]:
    if line not in idx:
        idx = idx.replace("## Mappe\n\n", "## Mappe\n\n" + line + "\n")
index.write_text(idx, encoding="utf-8")

log = root / "log.md"
entry = f"""
## [{today}] ingest | Seconda passata corpus smart contract security

- Estratto testo completo dei 20 PDF in cache temporanea `tmp/pdfs/fulltext/`.
- Aggiornate le 20 schede paper con sezione `Seconda passata - valutazione sperimentale`.
- Create le mappe [[Matrice comparativa dei paper smart contract security]], [[Dataset per smart contract vulnerability detection]], [[Metriche e baseline nei detector ML per smart contract]] e [[Tassonomia vulnerabilita smart contract]].
- Aggiornata [[Smart Contract Security Papers]] con i risultati della seconda passata.
- Aggiornato [[index]].
- Stato: corpus ora interrogabile per confronto metodologico; restano da fare letture ultra-dettagliate delle tabelle numeriche per alcuni paper con estrazione PDF rumorosa.
"""
log_text = log.read_text(encoding="utf-8")
if "ingest | Seconda passata corpus smart contract security" not in log_text:
    log.write_text(log_text.rstrip() + "\n" + entry.strip() + "\n", encoding="utf-8")

print("second pass applied")
