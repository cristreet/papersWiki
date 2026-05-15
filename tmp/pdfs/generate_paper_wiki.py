import json
from pathlib import Path

root = Path("LLM WIKI")
extracts = {
    it["name"]: it
    for it in json.loads(Path("tmp/pdfs/paper_extracts.json").read_text(encoding="utf-8"))
}
today = "2026-05-15"

papers = [
    {
        "key": "A Novel Smart Contract Vulnerability Detection Method Based on Information Graph and Ensemble Learning",
        "title": "SCVDIE-ENSEMBLE - Information Graph and Ensemble Learning for Vulnerability Detection",
        "short": "Ensemble di reti neurali e information graph per predire vulnerabilita nei contratti Ethereum, con attenzione al problema dei dataset piccoli.",
        "claims": [
            "Propone SCVDIE-ENSEMBLE, combinando CNN, RNN, RCNN, DNN, GRU, Bi-GRU e Transformer.",
            "Usa information graph e operation flow per rappresentare i contratti.",
            "Motivazione centrale: ridurre overfitting e fragilita quando i dati etichettati sono limitati.",
        ],
        "concepts": ["Smart contract vulnerability detection", "Machine learning for smart contract security", "Feature representations for smart contracts"],
        "methods": ["Ensemble learning", "Neural networks", "Information graph"],
        "vulns": [],
        "questions": [
            "Quanto il vantaggio deriva davvero dall ensemble rispetto alla rappresentazione information graph?",
            "Il benchmark usa split e dataset confrontabili con altri paper del corpus?",
        ],
    },
    {
        "key": "A Solicitous Approach to Smart Contract Verification",
        "title": "Solicitous - Direct Modeling for Smart Contract Verification",
        "short": "Approccio di verifica formale per Solidity basato su direct modeling e vincoli Horn, pensato per evitare passaggi intermedi che introducono imprecisione.",
        "claims": [
            "Introduce il direct modeling per tradurre semanticamente Solidity verso CHC.",
            "Mira a produrre invarianti di sicurezza e controesempi usando solver CHC.",
            "Si colloca nella linea della verifica automatica, non del rilevamento statistico.",
        ],
        "concepts": ["Smart contract verification", "Formal methods for smart contracts"],
        "methods": ["Constrained Horn Clauses", "Direct modeling", "Automated verification"],
        "vulns": [],
        "questions": [
            "Quali proprieta verifica meglio rispetto agli approcci basati su bytecode o IR?",
            "Quanto scala su contratti complessi e reali?",
        ],
    },
    {
        "key": "A survey on smart contract vulnerabilities Data sources detection and repair",
        "title": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
        "short": "Survey ampia su vulnerabilita degli smart contract, fonti dati, rilevamento, injection, difesa e riparazione.",
        "claims": [
            "Organizza le minacce a livello di linguaggio, virtual machine e blockchain.",
            "Raccoglie metodi di vulnerability detection, injection, defense e repair.",
            "Evidenzia direzioni future per ricerca su dati, tecniche e riparazione.",
        ],
        "concepts": ["Smart contract security surveys", "Smart contract vulnerability datasets", "Smart contract repair", "Smart contract vulnerability detection"],
        "methods": ["Survey", "Taxonomy"],
        "vulns": [],
        "questions": [
            "Quali tassonomie di vulnerabilita usa rispetto a SWC e DASP?",
            "Quali gap indica come piu maturi per una nuova ricerca?",
        ],
    },
    {
        "key": "A systematic literature review of undiscovered vulnerabilities and tools in smart contract technology",
        "title": "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology",
        "short": "Revisione sistematica della letteratura 2016-2021 per individuare vulnerabilita e tecnologie smart contract poco studiate, dataset usati e confronto tra tool.",
        "claims": [
            "Mappa vulnerabilita poco esplorate e limiti degli strumenti esistenti.",
            "Elenca dataset utili per modelli ML futuri.",
            "Confronta strumenti considerando vulnerabilita rilevate, falsi positivi, falsi negativi e caratteristiche operative.",
        ],
        "concepts": ["Smart contract security surveys", "Smart contract vulnerability datasets", "Smart contract verification"],
        "methods": ["Systematic literature review", "Tool comparison"],
        "vulns": [],
        "questions": [
            "Quali vulnerabilita risultano sottostudiate dopo il 2021?",
            "Quali dataset sono ancora disponibili e riusabili?",
        ],
    },
    {
        "key": "A_Detection_Method_for_Scarcity_Defect_of_Blockchain_Digital_Asset_based_on_Invariant_Analysis",
        "title": "Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis",
        "short": "Metodo specifico per rilevare difetti di scarsita negli asset digitali blockchain usando invarianti di trasferimento e swap.",
        "claims": [
            "Introduce otto scarcity defects in tre categorie.",
            "Propone transfer invariant e swap invariant come test oracle.",
            "Il focus e la conservazione corretta della quantita o scarsita degli asset gestiti da contratti.",
        ],
        "concepts": ["Smart contract vulnerability detection", "Formal methods for smart contracts"],
        "methods": ["Invariant analysis", "Test oracle"],
        "vulns": ["Scarcity defects"],
        "questions": [
            "I difetti di scarsita si sovrappongono a classi SWC note o richiedono una tassonomia separata?",
            "Gli invarianti sono generalizzabili fuori dagli asset fungibili e swap?",
        ],
    },
    {
        "key": "A_New_Smart_Contract_Anomaly_Detection_Method_by_Fusing_Opcode_and_Source_Code_Features_for_Blockchain_Services",
        "title": "Fusing Opcode and Source Code Features for Smart Contract Anomaly Detection",
        "short": "Metodo ML che combina n-grammi di opcode e feature semantiche dal source code con CodeBERT per rilevare anomalie/vulnerabilita.",
        "claims": [
            "Estrae 2-gram dagli opcode e token feature dal source code tramite CodeBERT.",
            "Fonde feature multilivello e valuta diversi classificatori ML.",
            "La fusione aiuta vari modelli, ma puo peggiorare KNN per effetto della dimensionalita.",
        ],
        "concepts": ["Smart contract vulnerability detection", "Machine learning for smart contract security", "Feature representations for smart contracts"],
        "methods": ["Opcode n-grams", "CodeBERT", "Feature fusion", "Random forest"],
        "vulns": [],
        "questions": [
            "La fusione migliora robustezza cross-dataset o solo performance intra-dataset?",
            "Quanto dipende dalla disponibilita simultanea di source code e bytecode?",
        ],
    },
    {
        "key": "An_Empirical_Evaluation_of_the_Effectiveness_of_Smart_Contract_Verification_Tools",
        "title": "Empirical Evaluation of Smart Contract Verification Tools",
        "short": "Valutazione empirica dell efficacia di tool di verifica smart contract, motivata dal costo di contratti vulnerabili immutabili una volta deployati.",
        "claims": [
            "Usa una prospettiva empirica sui tool esistenti, invece di proporre solo un nuovo detector.",
            "Evidenzia il bisogno di conoscere efficacia reale, falsi positivi e falsi negativi.",
            "Rilevante come paper di benchmark per confrontare tool del corpus.",
        ],
        "concepts": ["Smart contract verification", "Evaluation of smart contract tools"],
        "methods": ["Empirical evaluation", "Fault injection"],
        "vulns": [],
        "questions": [
            "Quali tool sono valutati e con quali classi di vulnerabilita?",
            "Il benchmark resta compatibile con tool moderni post-pubblicazione?",
        ],
    },
    {
        "key": "Aroc_An_Automatic_Repair_Framework_for_On-Chain_Smart_Contracts",
        "title": "Aroc - Automatic Repair Framework for On-Chain Smart Contracts",
        "short": "Framework di riparazione on-chain che protegge contratti gia deployati generando patch contract che bloccano transazioni malevole.",
        "claims": [
            "Affronta il problema che i contratti deployati non sono modificabili.",
            "Ripara senza cambiare il codice del contratto originale, usando patch contract.",
            "Dimostra il meccanismo su reentrancy, arithmetic bugs e unchecked low-level calls.",
        ],
        "concepts": ["Smart contract repair", "Smart contract vulnerability detection"],
        "methods": ["Patch contracts", "On-chain repair", "Path constraints"],
        "vulns": ["Reentrancy", "Arithmetic bugs", "Unchecked low-level calls"],
        "questions": [
            "Quali assunzioni servono per intercettare o abortire transazioni prima del danno?",
            "La riparazione introduce rischi di centralizzazione o nuovi failure mode?",
        ],
    },
    {
        "key": "ASSBert Active and semi-supervised bert for smart contract vulnerability detection",
        "title": "ASSBert - Active and Semi-Supervised BERT for Vulnerability Detection",
        "short": "Framework che combina active learning, semi-supervised learning e BERT per ridurre il bisogno di dati etichettati nella detection di vulnerabilita.",
        "claims": [
            "Parte dal problema pratico: molti contratti non sono etichettati e le etichette sono costose.",
            "Usa active learning per scegliere esempi informativi da annotare.",
            "Integra apprendimento semi-supervisionato per sfruttare dati non etichettati.",
        ],
        "concepts": ["Machine learning for smart contract security", "Smart contract vulnerability datasets", "Smart contract vulnerability detection"],
        "methods": ["BERT", "Active learning", "Semi-supervised learning"],
        "vulns": [],
        "questions": [
            "Quanto riduce davvero il carico di labeling rispetto a baselines supervisionate?",
            "Quali vulnerabilita beneficiano maggiormente del setup semi-supervisionato?",
        ],
    },
    {
        "key": "AUTOMATED MUTATION ANALYSIS FOR SMARTCONTRACT USING AMA TOOL WITH ENHANCED GA ANDMACHINE LEARNING APPROACH",
        "title": "AMA Tool - Automated Mutation Analysis for Smart Contracts",
        "short": "Approccio di mutation analysis per valutare la qualita delle test suite di smart contract, con generazione e ottimizzazione tramite GA e machine learning.",
        "claims": [
            "Tratta la mutation testing come modo per misurare efficacia dei test case.",
            "Propone AMA tool con enhanced genetic algorithm e machine learning.",
            "Si concentra sulla qualita del testing piu che sulla sola detection statica.",
        ],
        "concepts": ["Mutation analysis for smart contracts", "Evaluation of smart contract tools"],
        "methods": ["Mutation testing", "Genetic algorithm", "Machine learning"],
        "vulns": [],
        "questions": [
            "Quali mutation operator sono specifici per Solidity o smart contract?",
            "Come viene misurato il costo computazionale rispetto al beneficio sui test?",
        ],
    },
    {
        "key": "Automation and smart materials in detecting smart contracts vulnerabilities in Blockchain using deep learning",
        "title": "Deep Learning Models for Detecting Smart Contract Vulnerabilities",
        "short": "Paper applicativo che usa modelli deep learning per classificare vulnerabilita come reentrancy, tx.origin e denial of service.",
        "claims": [
            "Valuta classificazione binaria, multiclass e multilabel.",
            "Riporta risultati elevati su dataset preparati dagli autori.",
            "La conclusione segnala una limitazione importante: stesso dataset usato per training e testing nella fase corrente.",
        ],
        "concepts": ["Machine learning for smart contract security", "Smart contract vulnerability detection"],
        "methods": ["Deep learning", "Binary classification", "Multiclass classification", "Multilabel classification"],
        "vulns": ["Reentrancy", "tx.origin", "Denial of Service"],
        "questions": [
            "I risultati restano validi con split indipendenti o cross-project?",
            "Il dataset e abbastanza grande e pubblico da supportare replica?",
        ],
    },
    {
        "key": "AutoMESC_Automatic_Framework_for_Mining_and_Classifying_Ethereum_Smart_Contract_Vulnerabilities_and_Their_Fixes",
        "title": "AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes",
        "short": "Framework automatico per raccogliere vulnerabilita e fix di smart contract Ethereum da GitHub e CVE/NVD, classificandoli con tool esistenti.",
        "claims": [
            "Risponde alla mancanza di dataset aperti con vulnerabilita e fix.",
            "Usa sette tool di sicurezza smart contract per classificare e labelizzare i casi raccolti.",
            "Colleziona metadati utili per ricerca data-driven e confronto tra dataset.",
        ],
        "concepts": ["Smart contract vulnerability datasets", "Smart contract repair", "Smart contract vulnerability detection"],
        "methods": ["Dataset mining", "Tool-based labeling", "CVE/NVD mining"],
        "vulns": [],
        "questions": [
            "Quanto sono affidabili le label prodotte da tool automatici?",
            "I fix raccolti permettono studi causali su pattern di patch?",
        ],
    },
    {
        "key": "CBGRU A Detection Method of Smart Contract Vulnerability Based on a Hybrid Model",
        "title": "CBGRU - Hybrid CNN and BiGRU Model for Vulnerability Detection",
        "short": "Modello deep learning ibrido che combina Word2Vec, FastText, CNN e BiGRU per classificare vulnerabilita negli smart contract.",
        "claims": [
            "Costruisce una pipeline in quattro fasi: preprocessing, embedding, feature extraction, classificazione.",
            "Combina CNN su embedding Word2Vec e BiGRU su embedding FastText.",
            "Motiva l approccio come alternativa scalabile a regole esperte rigide.",
        ],
        "concepts": ["Machine learning for smart contract security", "Feature representations for smart contracts", "Smart contract vulnerability detection"],
        "methods": ["CNN", "BiGRU", "Word2Vec", "FastText"],
        "vulns": [],
        "questions": [
            "La combinazione di embedding cattura semantica di codice o prevalentemente pattern lessicali?",
            "Quali vulnerabilita e dataset supportano i risultati?",
        ],
    },
    {
        "key": "CodeNet_Code-Targeted_Convolutional_Neural_Network_Architecture_for_Smart_Contract_Vulnerability_Detection",
        "title": "CodeNet - Code-Targeted CNN for Smart Contract Vulnerability Detection",
        "short": "Architettura CNN mirata al codice per rilevare vulnerabilita evitando di perdere semantica e contesto nella trasformazione ingenua dei contratti in immagini.",
        "claims": [
            "Critica approcci CNN che trasformano codice in immagini ignorando semantica e contesto.",
            "Propone CodeNet come architettura piu adatta al codice smart contract.",
            "Riporta miglioramenti in efficacia e tempo rispetto a tool e metodi esistenti.",
        ],
        "concepts": ["Machine learning for smart contract security", "Feature representations for smart contracts", "Smart contract vulnerability detection"],
        "methods": ["Convolutional neural network", "Code representation"],
        "vulns": [],
        "questions": [
            "Quale parte dell architettura preserva concretamente il contesto del codice?",
            "Il confronto con tool statici e corretto per obiettivo e dataset?",
        ],
    },
    {
        "key": "Combining_Graph_Neural_Networks_With_Expert_Knowledge_for_Smart_Contract_Vulnerability_Detection",
        "title": "Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection",
        "short": "Metodo che combina graph neural networks e conoscenza esperta per rilevare vulnerabilita, cercando di superare la rigidita delle regole manuali.",
        "claims": [
            "Parte dal limite delle regole esperte: costose, non scalabili e aggirabili.",
            "Combina pattern esperti con rappresentazioni a grafo apprese da reti neurali.",
            "Si posiziona tra approcci simbolici/esperti e deep learning.",
        ],
        "concepts": ["Machine learning for smart contract security", "Feature representations for smart contracts", "Smart contract vulnerability detection"],
        "methods": ["Graph neural networks", "Expert knowledge", "Graph representation"],
        "vulns": [],
        "questions": [
            "La conoscenza esperta entra come feature, vincolo o label supervisionata?",
            "Quanto migliora generalizzazione rispetto a GNN senza expert knowledge?",
        ],
    },
    {
        "key": "ConFuzzius_A_Data_Dependency-Aware_Hybrid_Fuzzer_for_Smart_Contracts",
        "title": "ConFuzzius - Data Dependency-Aware Hybrid Fuzzer for Smart Contracts",
        "short": "Fuzzer ibrido per smart contract che usa analisi delle dipendenze dati, genetic algorithm e symbolic execution per trovare bug profondi.",
        "claims": [
            "Risponde al limite dei fuzzers che trovano soprattutto bug superficiali.",
            "Combina fuzzing evolutivo e symbolic execution.",
            "Usa data dependency analysis per migliorare copertura e ridurre falsi negativi.",
        ],
        "concepts": ["Smart contract fuzzing", "Smart contract vulnerability detection", "Smart contract verification"],
        "methods": ["Hybrid fuzzing", "Data dependency analysis", "Genetic algorithm", "Symbolic execution"],
        "vulns": [],
        "questions": [
            "Quali bug profondi trova che fuzzers tradizionali mancano?",
            "Quanto costa la componente symbolic execution in termini di scalabilita?",
        ],
    },
    {
        "key": "Data_Flow-driven_and_Attention_Mechanism-enabled_Smart_Contract_Vulnerability_Detection_for_Secure_and_Green_Blockchain-based_Service_Networks",
        "title": "Data Flow and Attention Mechanism for Smart Contract Vulnerability Detection",
        "short": "Framework che trasforma codice smart contract in data flow da AST e usa attention mechanism per rilevare vulnerabilita con alta recall.",
        "claims": [
            "Costruisce data flow a partire dall abstract syntax tree.",
            "Combina source code, data flow e tag in un modello con attention.",
            "Enfatizza la recall come metrica importante in contesti ad alta sicurezza.",
        ],
        "concepts": ["Machine learning for smart contract security", "Feature representations for smart contracts", "Smart contract vulnerability detection"],
        "methods": ["Data flow", "Attention mechanism", "AST"],
        "vulns": [],
        "questions": [
            "L alta recall aumenta falsi positivi operativamente tollerabili?",
            "La rappresentazione data-flow cattura vulnerabilita interprocedurali?",
        ],
    },
    {
        "key": "Enhancing Smart-Contract Security through Machine Learning A Survey of Approaches and Techniques",
        "title": "Survey - Machine Learning for Smart Contract Security",
        "short": "Survey completa su tecniche machine learning per la detection di vulnerabilita smart contract, con tassonomia di vulnerabilita, tool e approcci ML.",
        "claims": [
            "Colma un gap di review specifiche sul machine learning applicato alla sicurezza smart contract.",
            "Discute vulnerabilita comuni e strumenti di detection formalizzati.",
            "Raccoglie e confronta approcci ML-based per smart contract vulnerability detection.",
        ],
        "concepts": ["Smart contract security surveys", "Machine learning for smart contract security", "Smart contract vulnerability detection"],
        "methods": ["Survey", "Machine learning taxonomy"],
        "vulns": [],
        "questions": [
            "Quali linee ML emergono come piu mature: graph, sequence, opcode, source-code LMs?",
            "Quali problemi di dataset leakage o generalizzazione vengono evidenziati?",
        ],
    },
    {
        "key": "Security and Communication Networks - 2021 - Xu - A Novel Machine LearningÔÇÉBased Analysis Model for Smart Contract",
        "title": "Xu 2021 - AST Similarity and KNN for Smart Contract Vulnerability Analysis",
        "short": "Modello ML basato su similarita strutturale tra AST per rilevare otto tipi di vulnerabilita Solidity con KNN.",
        "claims": [
            "Estrae AST da smart contract etichettati e usa nodi figli condivisi per misurare similarita strutturale.",
            "Costruisce feature vector usati da un modello KNN.",
            "Copre otto vulnerabilita, tra cui reentrancy, arithmetic, access control, DoS, unchecked low-level calls, bad randomness e front running.",
        ],
        "concepts": ["Machine learning for smart contract security", "Feature representations for smart contracts", "Smart contract vulnerability detection"],
        "methods": ["AST", "Structural similarity", "KNN"],
        "vulns": ["Reentrancy", "Arithmetic", "Access Control", "Denial of Service", "Unchecked low-level calls", "Bad Randomness", "Front Running"],
        "questions": [
            "KNN su similarita AST generalizza a stili di codice nuovi?",
            "Come sono state validate le etichette SmartBugs-wild?",
        ],
    },
    {
        "key": "Softw Pract Exp - 2022 - Piantadosi - Detecting functional and securityÔÇÉrelated issues in smart contracts  A systematic",
        "title": "Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts",
        "short": "Systematic literature review sugli approcci per rilevare bug funzionali e vulnerabilita di sicurezza negli smart contract.",
        "claims": [
            "Inquadra smart contract come software immutabile, quindi difficile da correggere dopo deploy.",
            "Raccoglie approcci per trovare bug e vulnerabilita funzionali e di sicurezza.",
            "Collega vulnerabilita a proprieta come access control, availability, confidentiality, integrity e non-repudiation.",
        ],
        "concepts": ["Smart contract security surveys", "Smart contract vulnerability detection", "Smart contract verification"],
        "methods": ["Systematic literature review", "Taxonomy"],
        "vulns": ["SWC-100", "SWC-101", "SWC-102", "SWC-103", "SWC-104"],
        "questions": [
            "Come si sovrappone questa tassonomia con survey piu recenti?",
            "Quali approcci coprono bug funzionali oltre alle vulnerabilita security?",
        ],
    },
]

concept_defs = {
    "Smart contract vulnerability detection": ("concept", "Rilevamento di vulnerabilita negli smart contract tramite analisi statica, dinamica, fuzzing, verifica formale o modelli ML/DL.", ["Machine learning for smart contract security", "Smart contract verification", "Smart contract fuzzing", "Feature representations for smart contracts"]),
    "Machine learning for smart contract security": ("concept", "Uso di modelli supervisionati, semi-supervisionati, deep learning, language model e graph model per classificare o predire vulnerabilita.", ["Smart contract vulnerability datasets", "Feature representations for smart contracts", "Smart contract vulnerability detection"]),
    "Feature representations for smart contracts": ("concept", "Modi di rappresentare codice o bytecode smart contract per analisi automatica: AST, CFG, data-flow, opcode n-grams, graph, embedding testuali e CodeBERT.", ["Machine learning for smart contract security", "Smart contract vulnerability detection"]),
    "Smart contract verification": ("concept", "Famiglia di approcci che cercano garanzie piu formali o sistematiche sulle proprieta dei contratti: model checking, symbolic execution, CHC e tool di verifica.", ["Formal methods for smart contracts", "Evaluation of smart contract tools", "Smart contract fuzzing"]),
    "Formal methods for smart contracts": ("concept", "Applicazione di metodi formali come invarianti, CHC, symbolic execution e model checking per dimostrare o confutare proprieta di smart contract.", ["Smart contract verification"]),
    "Smart contract fuzzing": ("concept", "Tecniche di generazione automatica di input e transazioni per esplorare comportamenti di contratti e scoprire bug, spesso combinate con symbolic execution o genetic algorithms.", ["Smart contract vulnerability detection", "Smart contract verification"]),
    "Smart contract repair": ("concept", "Tecniche per correggere, mitigare o aggirare vulnerabilita in smart contract, inclusi fix off-chain, patch on-chain e dataset di vulnerabilita-fix.", ["Smart contract vulnerability datasets", "Smart contract vulnerability detection"]),
    "Smart contract vulnerability datasets": ("concept", "Raccolte di contratti vulnerabili, etichette, fix e metadati usate per addestrare, valutare e confrontare detector e tool.", ["Machine learning for smart contract security", "Evaluation of smart contract tools"]),
    "Smart contract security surveys": ("concept", "Survey e systematic literature review che organizzano vulnerabilita, strumenti, dataset, tecniche di detection, repair e trend di ricerca.", ["Smart contract vulnerability detection", "Smart contract vulnerability datasets"]),
    "Evaluation of smart contract tools": ("concept", "Valutazione empirica di tool, benchmark, mutation analysis, fault injection, falsi positivi, falsi negativi, copertura e costo operativo.", ["Smart contract verification", "Mutation analysis for smart contracts"]),
    "Mutation analysis for smart contracts": ("concept", "Uso di mutanti artificiali del codice per misurare la capacita delle test suite di individuare difetti nei contratti.", ["Evaluation of smart contract tools"]),
}


def yaml_list(xs, indent=2):
    if not xs:
        return "[]"
    sp = " " * indent
    return "\n" + "\n".join(f'{sp}- "{x}"' for x in xs)


def clip(text, n):
    text = " ".join((text or "").replace("\r", " ").split())
    return text[:n] + ("..." if len(text) > n else "")


src_dir = root / "wiki" / "sources"
src_dir.mkdir(parents=True, exist_ok=True)
for paper in papers:
    item = extracts[paper["key"]]
    file_path = item["file"].replace("LLM WIKI/", "")
    lines = [
        "---",
        "type: source-summary",
        f"created: {today}",
        f"updated: {today}",
        "status: seed",
        "tags:",
        "  - smart-contract-security",
        "  - paper",
        "sources: []",
        f'raw_file: "{file_path}"',
        f'pages: {item.get("pages", "") or ""}',
        "concepts:" + yaml_list(paper["concepts"], 2),
        "---\n",
        f'# {paper["title"]}\n',
        "## Sintesi\n",
        paper["short"] + "\n",
        "## Contributo principale\n",
    ]
    lines += [f"- {claim}" for claim in paper["claims"]]
    lines += ["\n## Metodo / approccio\n"]
    lines += [f"- {method}" for method in paper["methods"]]
    lines += ["\n## Vulnerabilita menzionate\n"]
    lines += [f"- {v}" for v in paper["vulns"]] if paper["vulns"] else ["- Non ancora estratte in dettaglio dalla prima passata."]
    lines += ["\n## Collegamenti concettuali\n"]
    lines += [f"- [[{concept}]]" for concept in paper["concepts"]]
    lines += [
        "\n## Evidenza estratta automaticamente\n",
        f'- Pagine PDF: {item.get("pages", "Non disponibile")}.',
        f"- Fonte grezza: `{file_path}`.",
    ]
    abstract = clip(item.get("abstract") or item.get("first_text", ""), 850)
    conclusion = clip(item.get("conclusion") or "", 650)
    lines.append(f"- Abstract rilevato: {abstract}" if abstract else "- Abstract rilevato: Non ancora estratto pulitamente.")
    lines.append(f"- Conclusione rilevata: {conclusion}" if conclusion else "- Conclusione rilevata: Non ancora estratta pulitamente nella prima passata.")
    lines += ["\n## Domande aperte\n"]
    lines += [f"- {question}" for question in paper["questions"]]
    lines += [
        "\n## Stato ingest\n",
        "- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.",
        "- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.",
    ]
    (src_dir / f'{paper["title"]}.md').write_text("\n".join(lines) + "\n", encoding="utf-8")

concept_to_papers = {name: [] for name in concept_defs}
for paper in papers:
    for concept in paper["concepts"]:
        concept_to_papers.setdefault(concept, []).append(paper["title"])

concept_dir = root / "wiki" / "concepts"
for name, (typ, desc, links) in concept_defs.items():
    papers_for_concept = concept_to_papers.get(name, [])
    lines = [
        "---",
        f"type: {typ}",
        f"created: {today}",
        f"updated: {today}",
        "status: seed",
        "tags:",
        "  - smart-contract-security",
        "sources:",
    ]
    if papers_for_concept:
        lines += [f'  - "[[{title}]]"' for title in papers_for_concept[:12]]
    else:
        lines.append('  - ""')
    lines += [
        "---\n",
        f"# {name}\n",
        "## Definizione\n",
        desc + "\n",
        "## Paper collegati\n",
    ]
    lines += [f"- [[{title}]]" for title in papers_for_concept] if papers_for_concept else ["- Nessun paper collegato nella prima passata."]
    lines += ["\n## Collegamenti\n"]
    lines += [f"- [[{link}]]" for link in links]
    lines += [
        "\n## Domande aperte\n",
        "- Quali dataset, metriche e baseline rendono comparabili i paper collegati?",
        "- Quali risultati sono robusti fuori dal dataset originale?\n",
    ]
    (concept_dir / f"{name}.md").write_text("\n".join(lines), encoding="utf-8")

map_dir = root / "wiki" / "maps"
map_dir.mkdir(parents=True, exist_ok=True)
lines = [
    "---",
    "type: map",
    f"created: {today}",
    f"updated: {today}",
    "status: seed",
    "tags:",
    "  - smart-contract-security",
    "  - papers",
    "---\n",
    "# Smart Contract Security Papers\n",
    "## Sintesi del corpus\n",
    "Il corpus iniziale contiene 20 paper su sicurezza degli smart contract. La maggioranza riguarda vulnerability detection con machine learning o deep learning; il resto copre verifica formale, fuzzing, repair, dataset, mutation analysis e survey sistematiche.\n",
    "## Cluster tematici\n",
    "- [[Machine learning for smart contract security]]: modelli CNN, RNN/GRU, BERT, CodeBERT, GNN, ensemble e KNN su rappresentazioni del codice.",
    "- [[Feature representations for smart contracts]]: AST, data-flow, opcode n-grams, information graph, embedding testuali e rappresentazioni a grafo.",
    "- [[Smart contract verification]] e [[Formal methods for smart contracts]]: CHC, direct modeling, symbolic execution, invariant analysis e valutazioni empiriche dei tool.",
    "- [[Smart contract fuzzing]]: fuzzing ibrido data-dependency-aware.",
    "- [[Smart contract repair]]: patching on-chain e mining di fix.",
    "- [[Smart contract vulnerability datasets]]: raccolta, labeling, dataset leakage e scarsita di dati etichettati.",
    "- [[Smart contract security surveys]]: survey e SLR che organizzano campo, tool, vulnerabilita e gap.\n",
    "## Paper acquisiti\n",
]
lines += [f'- [[{paper["title"]}]] - {paper["short"]}' for paper in papers]
lines += [
    "\n## Lettura trasversale iniziale\n",
    "- Tema dominante: passaggio da regole esperte e tool statici verso modelli data-driven, con forte dipendenza da dataset e rappresentazioni del codice.",
    "- Tensione ricorrente: accuratezza dichiarata vs generalizzazione reale, soprattutto quando dataset, split, labeling e baseline non sono omogenei.",
    "- Area complementare: verifica formale e fuzzing cercano garanzie o copertura piu sistematiche rispetto alla pura classificazione ML.",
    "- Area applicativa critica: repair e dataset di fix sono meno numerosi ma importanti per passare dalla detection all azione.\n",
    "## Prossime acquisizioni profonde consigliate\n",
    "1. Estrarre per ogni paper dataset, metriche, baseline e vulnerabilita supportate.",
    "2. Creare una matrice comparativa ML/DL vs formal verification vs fuzzing vs repair.",
    "3. Separare paper survey da paper metodo, per evitare di pesare allo stesso modo evidenza primaria e secondaria.",
    "4. Verificare disponibilita di codice e dataset per i paper piu promettenti.\n",
]
(map_dir / "Smart Contract Security Papers.md").write_text("\n".join(lines), encoding="utf-8")

home = root / "Home.md"
home_text = home.read_text(encoding="utf-8")
if "[[Smart Contract Security Papers]]" not in home_text:
    home_text = home_text.replace("## Prime mappe\n", "## Prime mappe\n\n- [[Smart Contract Security Papers]]\n")
    home.write_text(home_text, encoding="utf-8")

index = root / "index.md"
new_index = """# Index

Catalogo contenutistico del wiki. L'agente legge questo file all'inizio di ogni query per orientarsi.

## Mappe

- [[Home]] - Porta d'ingresso al vault.
- [[Smart Contract Security Papers]] - Mappa del corpus iniziale di 20 paper su sicurezza, detection, verifica, fuzzing, repair e dataset per smart contract.

## Fonti

- [[LLM Wiki - File di idee]] - Fonte iniziale che definisce il pattern LLM Wiki: raw sources, wiki mantenuto dall'agente, schema operativo, ingest, query, lint, indice e log.
"""
for paper in papers:
    new_index += f'- [[{paper["title"]}]] - {paper["short"]}\n'
new_index += """
## Concetti

- [[LLM Wiki]] - Pattern per costruire una knowledge base personale in cui l'agente mantiene un wiki persistente sopra fonti grezze.
- [[Wiki persistente]] - Differenza centrale rispetto al RAG: la sintesi viene compilata e mantenuta nel tempo invece di essere riscoperta a ogni domanda.
"""
for name, (_, desc, _) in concept_defs.items():
    new_index += f"- [[{name}]] - {desc}\n"
new_index += """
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
"""
index.write_text(new_index, encoding="utf-8")

log = root / "log.md"
entry = """
## [2026-05-15] ingest | Corpus paper smart contract security

- Acquisiti 20 PDF da `raw/papers/`.
- Create 20 schede fonte in `wiki/sources/` con sintesi, metodo, collegamenti concettuali, evidenza estratta e domande aperte.
- Creata la mappa [[Smart Contract Security Papers]].
- Create pagine concetto per detection, machine learning, feature representation, verification, formal methods, fuzzing, repair, dataset, survey, evaluation e mutation analysis.
- Aggiornato [[index]] e collegata la mappa da [[Home]].
- Stato: prima passata seed completata; seconda passata consigliata su dataset, metriche, baseline e minacce alla validita.
"""
log_text = log.read_text(encoding="utf-8")
if "ingest | Corpus paper smart contract security" not in log_text:
    log.write_text(log_text.rstrip() + "\n" + entry.strip() + "\n", encoding="utf-8")

print(f"generated {len(papers)} paper source pages, {len(concept_defs)} concept pages, 1 map")
