import argparse
import json
import re
import urllib.error
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape


COLUMNS = [
    "Tool",
    "Description",
    "Article Introducer",
    "Paper Title",
    "Paper MD Link",
    "Open Source",
    "Link",
    "Year",
    "Pub. Date",
    "Last Update",
    "Source Language",
]


def row(tool, description, article, open_source="Non documentato", link="", year="", pub_date="", language="", last_update=""):
    return {
        "Tool": tool,
        "Description": description,
        "Article Introducer": article,
        "Open Source": open_source,
        "Link": link,
        "Year": year,
        "Pub. Date": pub_date,
        "Last Update": last_update or "Non documentato",
        "Source Language": language or "Non documentato",
    }


WIKI_SOURCE_DIR = Path("LLM WIKI/wiki/sources")

SOURCE_TITLES = {
    "SCVDIE-ENSEMBLE - Information Graph and Ensemble Learning for Vulnerability Detection",
    "Solicitous - Direct Modeling for Smart Contract Verification",
    "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology",
    "Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis",
    "Fusing Opcode and Source Code Features for Smart Contract Anomaly Detection",
    "Empirical Evaluation of Smart Contract Verification Tools",
    "Aroc - Automatic Repair Framework for On-Chain Smart Contracts",
    "ASSBert - Active and Semi-Supervised BERT for Vulnerability Detection",
    "AMA Tool - Automated Mutation Analysis for Smart Contracts",
    "Deep Learning Models for Detecting Smart Contract Vulnerabilities",
    "AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes",
    "CBGRU - Hybrid CNN and BiGRU Model for Vulnerability Detection",
    "CodeNet - Code-Targeted CNN for Smart Contract Vulnerability Detection",
    "Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection",
    "ConFuzzius - Data Dependency-Aware Hybrid Fuzzer for Smart Contracts",
    "Data Flow and Attention Mechanism for Smart Contract Vulnerability Detection",
    "Survey - Machine Learning for Smart Contract Security",
    "Xu 2021 - AST Similarity and KNN for Smart Contract Vulnerability Analysis",
    "Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts",
}

SOURCE_OVERRIDES = {
    "Luu et al., Making Smart Contracts Smarter": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "ConsenSys Diligence / MythX ecosystem; cited across the corpus": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Tsankov et al., Securify: Practical Security Analysis of Smart Contracts": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Feist et al., Slither: A Static Analysis Framework for Smart Contracts": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Tikhomirov et al., SmartCheck: Static Analysis of Ethereum Smart Contracts": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Mossberg et al., Manticore: A User-Friendly Symbolic Execution Framework": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Nikolic et al., Finding The Greedy, Prodigal, and Suicidal Contracts at Scale": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Torres et al., Osiris: Hunting for Integer Bugs in Ethereum Smart Contracts": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Kalra et al., ZEUS: Analyzing Safety of Smart Contracts": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Jiang et al., ContractFuzzer: Fuzzing Smart Contracts for Vulnerability Detection": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "Nguyen et al., sFuzz: An Efficient Adaptive Fuzzer for Solidity Smart Contracts": "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair",
    "He et al., Learning to Fuzz from Symbolic Execution with Application to Smart Contracts": "ConFuzzius - Data Dependency-Aware Hybrid Fuzzer for Smart Contracts",
    "Grech et al., MadMax": "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology",
    "Gao et al., SmartEmbed": "Survey - Machine Learning for Smart Contract Security",
    "Ashizawa et al., Eth2Vec": "Survey - Machine Learning for Smart Contract Security",
    "Wu et al., Peculiar": "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology",
}


def source_title_for(item):
    article = item["Article Introducer"]
    if article in SOURCE_TITLES:
        return article
    return SOURCE_OVERRIDES.get(article, "Non documentato")


def source_md_link(source_title):
    if source_title == "Non documentato":
        return "Non documentato"
    return str((WIKI_SOURCE_DIR / f"{source_title}.md").resolve())


def add_source_columns(rows):
    for item in rows:
        source_title = source_title_for(item)
        item["Paper Title"] = source_title
        item["Paper MD Link"] = source_md_link(source_title)
    return rows


ROWS = [
    row("Oyente", "Symbolic-execution analyzer for Ethereum smart contracts; detects reentrancy, transaction-order dependence, timestamp dependence and related bugs.", "Luu et al., Making Smart Contracts Smarter", "si", "https://github.com/enzymefinance/oyente", "2016", "2016"),
    row("Mythril", "Security analysis tool for EVM bytecode using symbolic execution, SMT solving and taint analysis.", "ConsenSys Diligence / MythX ecosystem; cited across the corpus", "si", "https://github.com/ConsenSysDiligence/mythril", "2017", "2017"),
    row("Securify", "Static security analyzer that extracts semantic facts from smart contracts and checks compliance/violation patterns.", "Tsankov et al., Securify: Practical Security Analysis of Smart Contracts", "si", "https://github.com/eth-sri/securify", "2018", "2018"),
    row("Securify2", "Later implementation/evolution of Securify used as a baseline in empirical tool evaluations.", "Empirical Evaluation of Smart Contract Verification Tools", "si", "https://github.com/eth-sri/securify2", "2020", "2020"),
    row("Slither", "Static analysis framework for Solidity smart contracts with detectors, printers and code-understanding utilities.", "Feist et al., Slither: A Static Analysis Framework for Smart Contracts", "si", "https://github.com/crytic/slither", "2019", "2019"),
    row("SmartCheck", "Static analyzer that converts Solidity source code to an XML intermediate representation and checks XPath vulnerability patterns.", "Tikhomirov et al., SmartCheck: Static Analysis of Ethereum Smart Contracts", "si", "https://github.com/smartdec/smartcheck", "2018", "2018"),
    row("Manticore", "Symbolic execution framework for binaries and smart contracts; used as a smart-contract verification baseline.", "Mossberg et al., Manticore: A User-Friendly Symbolic Execution Framework", "si", "https://github.com/trailofbits/manticore", "2019", "2019"),
    row("MAIAN", "Analysis tool for finding trace vulnerabilities in Ethereum smart contracts such as prodigal, suicidal and greedy behavior.", "Nikolic et al., Finding The Greedy, Prodigal, and Suicidal Contracts at Scale", "si", "https://github.com/MAIAN-tool/MAIAN", "2018", "2018"),
    row("Osiris", "Bytecode-level symbolic execution and taint-analysis tool focused on integer bugs in Ethereum smart contracts.", "Torres et al., Osiris: Hunting for Integer Bugs in Ethereum Smart Contracts", "si", "https://github.com/christoftorres/Osiris", "2018", "2018"),
    row("ZEUS", "Formal verification framework for smart contracts using abstract interpretation and symbolic model checking.", "Kalra et al., ZEUS: Analyzing Safety of Smart Contracts", "no", "", "2018", "2018"),
    row("ContractFuzzer", "Hybrid/fuzzing framework for testing Ethereum smart contracts for security vulnerabilities.", "Jiang et al., ContractFuzzer: Fuzzing Smart Contracts for Vulnerability Detection", "si", "https://github.com/gongbell/ContractFuzzer", "2018", "2018"),
    row("sFuzz", "Adaptive fuzzing engine for EVM smart contracts.", "Nguyen et al., sFuzz: An Efficient Adaptive Fuzzer for Solidity Smart Contracts", "si", "https://github.com/duytai/sFuzz", "2020", "2020"),
    row("ILF", "Learning-based smart-contract fuzzer used as a baseline in ConFuzzius.", "He et al., Learning to Fuzz from Symbolic Execution with Application to Smart Contracts", "si", "https://github.com/eth-sri/ilf", "2019", "2019"),
    row("M-Pro", "Manticore-based/proxy baseline cited in the SLR table for Ethereum static analysis.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/QuanZhang-William/M-Pro", "Non documentato", "Non documentato"),
    row("Solc-Verify", "Modular verifier for Solidity contracts used as a formal-verification baseline.", "Solicitous - Direct Modeling for Smart Contract Verification", "si", "https://github.com/SRI-CSL/solidity", "2019", "2019"),
    row("VeriSol", "Microsoft verifier for Solidity smart contracts.", "Solicitous - Direct Modeling for Smart Contract Verification", "si", "https://github.com/microsoft/verisol", "2019", "2019"),
    row("Solicitous", "Direct-modeling verifier for Solidity based on Horn constraints, designed to avoid lossy intermediate translations.", "Solicitous - Direct Modeling for Smart Contract Verification", "Non documentato", "", "Non documentato", "Non documentato"),
    row("ConFuzzius", "Data-dependency-aware hybrid fuzzer combining fuzzing, symbolic execution and genetic algorithms.", "ConFuzzius - Data Dependency-Aware Hybrid Fuzzer for Smart Contracts", "si", "https://github.com/christoftorres/ConFuzzius", "2021", "2021"),
    row("ConFuzzius-BI", "Variant/adaptation of ConFuzzius for scarcity-defect detection through invariant-guided fuzzing.", "Scarcity Defect Detection for Blockchain Digital Assets via Invariant Analysis", "Non documentato", "", "2023", "2023"),
    row("Aroc", "Automatic on-chain repair framework that deploys patch contracts to block transactions triggering vulnerabilities.", "Aroc - Automatic Repair Framework for On-Chain Smart Contracts", "no", "", "2022", "2022"),
    row("ASSBert", "Active and semi-supervised BERT framework for smart-contract vulnerability detection with reduced labeled-data requirements.", "ASSBert - Active and Semi-Supervised BERT for Vulnerability Detection", "Non documentato", "", "2023", "2023"),
    row("AMA Tool / AMAT", "Automated mutation-analysis tool for smart contracts using enhanced genetic algorithms and machine learning for test-suite assessment.", "AMA Tool - Automated Mutation Analysis for Smart Contracts", "Non documentato", "", "2023", "2023"),
    row("AutoMESC", "Framework for mining and classifying Ethereum smart-contract vulnerabilities and fixes from GitHub, CVE/NVD and existing datasets.", "AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes", "Non documentato", "", "2022", "2022"),
    row("CBGRU", "Hybrid deep-learning detector that combines CNN, BiGRU, Word2Vec and FastText for smart-contract vulnerability classification.", "CBGRU - Hybrid CNN and BiGRU Model for Vulnerability Detection", "Non documentato", "", "2023", "2023"),
    row("CodeNet", "Code-targeted CNN architecture for detecting smart-contract vulnerabilities from bytecode/code representations.", "CodeNet - Code-Targeted CNN for Smart Contract Vulnerability Detection", "no", "", "2022", "2022"),
    row("CGE", "Graph-neural-network detector that combines contract graphs with expert vulnerability knowledge.", "Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection", "si", "https://github.com/Messi-Q/CGE", "2023", "2023"),
    row("SCVDIE-ENSEMBLE", "Information-graph and ensemble-learning detector for Ethereum smart-contract vulnerability prediction.", "SCVDIE-ENSEMBLE - Information Graph and Ensemble Learning for Vulnerability Detection", "Non documentato", "", "2023", "2023"),
    row("Data-flow attention framework", "AST/data-flow based attention mechanism framework for smart-contract vulnerability detection.", "Data Flow and Attention Mechanism for Smart Contract Vulnerability Detection", "Non documentato", "", "2023", "2023"),
    row("AST-KNN model", "KNN vulnerability-analysis model using structural similarity between Solidity ASTs.", "Xu 2021 - AST Similarity and KNN for Smart Contract Vulnerability Analysis", "Non documentato", "", "2021", "2021"),
    row("Opcode/source feature fusion detector", "ML detector combining opcode n-grams and source-code semantic features with CodeBERT-style representations.", "Fusing Opcode and Source Code Features for Smart Contract Anomaly Detection", "Non documentato", "", "2022", "2022"),

    row("HFContractFuzzer", "Dynamic analyzer/fuzzer for Hyperledger Fabric smart contracts cited in the SLR table.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("MadMax", "Static analyzer for gas-focused Ethereum smart-contract vulnerabilities.", "Grech et al., MadMax", "si", "https://github.com/nevillegrech/MadMax", "2018", "2018"),
    row("eThor", "Static/formal analysis tool for Ethereum smart contracts cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://secpriv.wien/ethor", "2018", "2018"),
    row("SAFEVM", "Virtual appliance/framework for safe EVM analysis cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "http://costa.fdi.ucm.es/papers/costa/safevm.ova", "Non documentato", "Non documentato"),
    row("SCStudio", "Static-analysis framework/tool for Ethereum smart contracts cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/FISCO-BCOS/SCStudio", "Non documentato", "Non documentato"),
    row("AEGIS", "Dynamic analysis framework for Ethereum smart-contract vulnerabilities.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/christoftorres/Aegis", "2020", "2020"),
    row("SmartScan", "Hybrid online analyzer for Ethereum smart contracts cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "https://smartscan.cs.ryerson.ca:4638/", "Non documentato", "Non documentato"),
    row("SGUARD", "Static/off-chain repair tool that applies fix templates for Solidity smart contracts.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/reentrancy/sGuard", "2019", "2019"),
    row("WANA", "Scalable symbolic-execution vulnerability detection tool for Wasm bytecode / EOSIO smart contracts.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/gongbell/wana", "2021", "2021"),
    row("SolAnalyser", "Hybrid Ethereum smart-contract analyzer cited in the SLR comparison.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("Artemis", "Improved smart-contract validation/detection tool cited by the surveys.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "no", "", "2020", "2020"),
    row("ContractWard", "Machine-learning/static detector for Ethereum smart-contract vulnerabilities.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "no", "", "2021", "2021"),
    row("ReGuard", "Dynamic analyzer for reentrancy/reentry errors in smart contracts.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "no", "", "2018", "2018"),
    row("SCScan", "SVM-based scanning system for smart-contract vulnerability detection.", "Survey - Machine Learning for Smart Contract Security", "no", "", "2020", "2020"),
    row("SmartEmbed", "Web service/tool for clone and bug detection in smart contracts through structural code embedding.", "Gao et al., SmartEmbed", "si", "https://github.com/beyondacm/SmartEmbed", "2019", "2019"),
    row("GasFuzzer", "Hybrid analyzer/fuzzer for gas-related Ethereum smart-contract issues cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("DEPOSafe", "Behavior-modeling/hybrid detection tool for fake deposit vulnerabilities.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "no", "", "2020", "2020"),
    row("ReDefender", "Dynamic Ethereum smart-contract defense/detection tool cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("Clairvoyance", "Static analyzer/tool documentation cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "https://toolman-demo.readthedocs.io/en/latest/index.html", "Non documentato", "Non documentato"),
    row("Solar", "Static analyzer for Ethereum smart contracts cited in survey/SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("VULTRON", "Dynamic vulnerability detector for catching vulnerable smart contracts.", "Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts", "no", "", "2019", "2019"),
    row("Targy", "Dynamic fuzzing tool implemented in/around sFuzz and cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("SASC", "Static analysis method/tool for Ethereum smart contracts.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "no", "", "2018", "2018"),
    row("EtherSolve", "Static control-flow/decompilation framework for Ethereum bytecode.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/SeUniVr/EtherSolve", "2021", "2021"),
    row("DeeSCVHunter", "Deep-learning detector for smart-contract vulnerabilities.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/MRdoulestar/DeeSCVHunter", "2022", "2022"),
    row("Eth2Vec", "Machine-learning static-analysis tool that learns contract-wide code representations for vulnerability detection.", "Ashizawa et al., Eth2Vec", "si", "https://github.com/fseclab-osaka/eth2vec", "2021", "2021"),
    row("VSCL", "Machine-learning/static framework cited in the SLR table alongside Oyente, Mythril and Vandal.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("ESAF", "Hybrid analyzer/framework for Ethereum smart contracts cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/alopezvivar/ESAF-PSEUDOCODE", "Non documentato", "Non documentato"),
    row("Solidifier", "Static analysis / transformation framework cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/blockhousetech/research/tree/master/Solidifier", "Non documentato", "Non documentato"),
    row("Peculiar", "Pre-training/data-flow based vulnerability detector for Ethereum smart contracts.", "Wu et al., Peculiar", "si", "https://github.com/wuhongjun15/Peculiar", "2021", "2021"),
    row("EtherProv", "Hybrid provenance-oriented framework for Ethereum smart-contract vulnerability analysis.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/shomzy/EtherProv", "2021", "2021"),
    row("SmartGift", "Dynamic/machine-learning framework cited by the SLR for Ethereum smart-contract analysis.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/chaoweilanmaohahaha/SmartGift", "Non documentato", "Non documentato"),
    row("AME / AMEVulDetector", "Expert-model assisted machine-learning detector for Ethereum/VNT Chain smart-contract vulnerabilities.", "Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection", "si", "https://github.com/Messi-Q/AMEVulDetector", "2021", "2021"),
    row("SC-VDM", "Static machine-learning vulnerability detection model for Ethereum contracts cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("GPSCVulDetector", "Graph/expert-knowledge based vulnerability detector for Ethereum/VNT Chain smart contracts.", "Combining Graph Neural Networks with Expert Knowledge for Vulnerability Detection", "si", "https://github.com/Messi-Q/GPSCVulDetector", "2023", "2023"),
    row("EOSFuzzer", "Hybrid black-box fuzz testing framework for EOSIO smart contracts.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "no", "", "2020", "2020"),
    row("MSgramDataset / MSgram", "Dataset/code artifact for S-gram/M-gram style semantic-aware smart-contract security auditing.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/yz1019117968/MSgramDataset", "Non documentato", "Non documentato"),
    row("ReJection", "Static analyzer/tool cited by the SLR for Ethereum smart-contract vulnerability detection.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("VulDeeSmartContract", "Machine-learning detector/artifact for smart-contract vulnerability detection.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/MessiQ/VulDeeSmartContract", "Non documentato", "Non documentato"),
    row("NPChecker", "Static analyzer for Ethereum smart contracts cited by the SLR.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "no", "", "Non documentato", "Non documentato"),
    row("SoliAudit", "Hybrid machine-learning audit framework for smart-contract vulnerability detection.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/jianwei76/SoliAudit", "2022", "2022"),
    row("EVMFuzzer", "Differential fuzzing tool for detecting vulnerabilities in EVM implementations.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/gongbell/evmfuzzer", "2019", "2019"),
    row("Harvey", "Greybox/program-analysis guided fuzzer for smart contracts.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/ConsenSys/harvey", "2019", "2019"),
    row("TMP", "Deep-learning source-code detector cited in the survey comparison table.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "", "Non documentato", "Non documentato"),
    row("SCRepair", "Off-chain repair tool for smart contracts using fix templates.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/SCRepair/SCRepair", "2020", "2020"),
    row("SMARTSHIELD", "Bytecode-level smart-contract repair/protection tool.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "no", "", "2020", "2020"),
    row("EVMPATCH", "Bytecode rewriter for patching EVM smart contracts while preserving compatibility.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/uni-due-syssec/evmpatch", "2021", "2021"),
    row("SolidiFI", "Automated bug-injection benchmark/tool for evaluating smart-contract analysis tools.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/DependableSystemsLab/SolidiFI", "2020", "2020"),
    row("SmartBugs", "Framework/curated benchmark to run smart-contract analysis tools on vulnerability datasets.", "ASSBert - Active and Semi-Supervised BERT for Vulnerability Detection", "si", "https://github.com/smartbugs/smartbugs", "2020", "2020"),
    row("SmartContractSecurity", "Manual smart-contract vulnerability data/resource cited in the survey data-collection table.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/smartbugs/smart-contracts", "Non documentato", "Non documentato"),
    row("DASP", "DASP Top 10 vulnerability taxonomy/resource used as a smart-contract security data source.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/dasp-top10/dasp", "2018", "2018"),
    row("Crytic", "Smart-contract security tooling/ecosystem cited as a vulnerability data/resource source.", "Survey - Smart Contract Vulnerabilities, Data Sources, Detection and Repair", "si", "https://github.com/crytic", "Non documentato", "Non documentato"),
    row("Solhint", "Solidity linter used by AutoMESC as one of seven labeling/security tools.", "AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes", "si", "https://github.com/protofire/solhint", "2017", "2017"),
    row("HoneyBadger", "Symbolic-execution tool for detecting honeypots in Ethereum smart contracts.", "AutoMESC - Mining and Classifying Ethereum Vulnerabilities and Fixes", "si", "https://github.com/christoftorres/HoneyBadger", "2019", "2019"),
    row("Ethlint", "Solidity linter cited in the SLR tool lists.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/duaraghav8/Ethlint", "2017", "2017"),
    row("Mythos", "Smart-contract analyzer/tool cited in the SLR tool lists.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "Non documentato", "", "Non documentato", "Non documentato"),
    row("Solgraph", "Control-flow visualization/analysis tool for Solidity contracts cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/raineorshine/solgraph", "2016", "2016"),
    row("ContractLarva", "Runtime verification/monitoring tool for Ethereum smart contracts cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/gordonpace/contractLarva", "2018", "2018"),
    row("SolMet", "Metric extraction/analysis tool for Solidity contracts cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/chicxurug/SolMet", "2018", "2018"),
    row("EthIR", "Ethereum bytecode analysis/decompilation tool cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/costa-group/EthIR", "2018", "2018"),
    row("Erays", "EVM reverse-engineering/decompilation tool cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/pirapira/ethereum-dasm", "2016", "2016"),
    row("Rattle", "EVM static-analysis/decompiler framework cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/crytic/rattle", "2018", "2018"),
    row("EtherTrust", "Static/formal analyzer for Ethereum smart contracts cited in SLR baselines.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/pirapira/ethertrust", "2018", "2018"),
    row("teEther", "Exploit generation tool for Ethereum smart contracts.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/nescio007/teether", "2018", "2018"),
    row("sCompile", "Critical path identification and static analysis framework for smart contracts.", "Survey - Machine Learning for Smart Contract Security", "si", "https://github.com/smartcontract-detect-yzu/scompile", "2019", "2019"),
    row("Sereum", "Runtime monitoring system for reentrancy attacks in Ethereum smart contracts.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "si", "https://github.com/nescio007/sereum", "2019", "2019"),
    row("ECFChecker", "Tool/framework for checking effectively callback-free properties in smart contracts.", "SLR - Undiscovered Vulnerabilities and Tools in Smart Contract Technology", "Non documentato", "", "2018", "2018"),
    row("KEVM", "Formal semantics and verification framework for the Ethereum Virtual Machine.", "Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts", "si", "https://github.com/runtimeverification/evm-semantics", "2018", "2018"),
    row("Remix", "Browser-based Ethereum IDE with analysis/debugging plugins; cited as a baseline/tool in SLRs.", "Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts", "si", "https://github.com/ethereum/remix-project", "2016", "2016"),
    row("DefectChecker", "Symbolic-execution based tool for detecting eight smart-contract defect types.", "Survey - Machine Learning for Smart Contract Security", "Non documentato", "", "2021", "2021"),
    row("SigRec", "Type-aware symbolic-execution tool for recovering function signatures from Ethereum contract bytecode.", "Survey - Machine Learning for Smart Contract Security", "Non documentato", "", "2020", "2020"),
    row("SoliDetector", "Ontology/knowledge-graph based Solidity defect detector using SPARQL rules.", "Survey - Machine Learning for Smart Contract Security", "Non documentato", "", "2020", "2020"),
]


def github_repo(url):
    match = re.search(r"github\.com/([^/\s]+)/([^/\s#?]+)", url or "", re.I)
    if not match:
        return None
    owner, repo = match.group(1), match.group(2)
    repo = repo.replace(".git", "")
    return owner, repo


def fetch_github_metadata(rows):
    cache = {}
    for item in rows:
        repo = github_repo(item["Link"])
        if not repo:
            continue
        owner, name = repo
        key = f"{owner}/{name}"
        if key not in cache:
            url = f"https://api.github.com/repos/{owner}/{name}"
            req = urllib.request.Request(url, headers={"User-Agent": "codex-tools-export"})
            try:
                with urllib.request.urlopen(req, timeout=20) as response:
                    payload = json.loads(response.read().decode("utf-8"))
                cache[key] = {
                    "pushed_at": payload.get("pushed_at") or "",
                    "language": payload.get("language") or "",
                    "html_url": payload.get("html_url") or item["Link"],
                }
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
                cache[key] = {}
        meta = cache.get(key, {})
        if meta.get("pushed_at"):
            item["Last Update"] = meta["pushed_at"][:10]
        if meta.get("language"):
            item["Source Language"] = meta["language"]
        if meta.get("html_url") and not item["Link"].startswith(meta["html_url"]):
            item["Link"] = meta["html_url"]
    return cache


def col_letter(index):
    letters = ""
    while index:
        index, rem = divmod(index - 1, 26)
        letters = chr(65 + rem) + letters
    return letters


def inline_cell(value):
    value = "" if value is None else str(value)
    return f'<c t="inlineStr"><is><t xml:space="preserve">{escape(value)}</t></is></c>'


def sheet_xml(rows):
    data = [COLUMNS] + [[row.get(col, "") for col in COLUMNS] for row in rows]
    lines = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">',
        '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>',
        '<cols>',
    ]
    widths = [28, 70, 55, 60, 90, 15, 70, 14, 16, 16, 20]
    for idx, width in enumerate(widths, 1):
        lines.append(f'<col min="{idx}" max="{idx}" width="{width}" customWidth="1"/>')
    lines.append('</cols><sheetData>')
    for r_idx, values in enumerate(data, 1):
        style = ' s="1"' if r_idx == 1 else ""
        lines.append(f'<row r="{r_idx}">')
        for c_idx, value in enumerate(values, 1):
            ref = f"{col_letter(c_idx)}{r_idx}"
            lines.append(f'<c r="{ref}"{style} t="inlineStr"><is><t xml:space="preserve">{escape(str(value))}</t></is></c>')
        lines.append("</row>")
    lines.append('</sheetData><autoFilter ref="A1:K1"/></worksheet>')
    return "".join(lines)


def write_xlsx(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    files = {
        "[Content_Types].xml": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>""",
        "_rels/.rels": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>""",
        "xl/_rels/workbook.xml.rels": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>""",
        "xl/workbook.xml": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheets><sheet name="Tools" sheetId="1" r:id="rId1"/></sheets>
</workbook>""",
        "xl/styles.xml": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts>
<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>
<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs>
</styleSheet>""",
        "docProps/app.xml": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
<Application>Codex</Application>
</Properties>""",
        "docProps/core.xml": f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<dc:title>Smart contract security tools corpus</dc:title>
<dc:creator>Codex</dc:creator>
<dcterms:created xsi:type="dcterms:W3CDTF">{datetime.utcnow().isoformat(timespec="seconds")}Z</dcterms:created>
</cp:coreProperties>""",
        "xl/worksheets/sheet1.xml": sheet_xml(rows),
    }
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in files.items():
            archive.writestr(name, content)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="LLM WIKI/wiki/maps/tool_corpus_smart_contract_security.xlsx")
    parser.add_argument("--metadata", default="tmp/tools_export/github_metadata.json")
    parser.add_argument("--fetch-github", action="store_true")
    args = parser.parse_args()

    rows = add_source_columns(sorted(ROWS, key=lambda item: item["Tool"].lower()))
    metadata = {}
    if args.fetch_github:
        metadata = fetch_github_metadata(rows)
        Path(args.metadata).parent.mkdir(parents=True, exist_ok=True)
        Path(args.metadata).write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")

    write_xlsx(Path(args.output), rows)
    print(json.dumps({"output": args.output, "rows": len(rows), "metadata_repos": len(metadata)}, indent=2))


if __name__ == "__main__":
    main()
