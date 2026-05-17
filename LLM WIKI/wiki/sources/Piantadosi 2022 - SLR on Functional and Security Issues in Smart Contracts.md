---
type: source-summary
created: 2026-05-15
updated: 2026-05-17
status: active
tags:
  - smart-contract-security
  - paper
sources: []
raw_file: "raw/papers/Softw Pract Exp - 2022 - Piantadosi - Detecting functional and securityÔÇÉrelated issues in smart contracts  A systematic.pdf"
pages: 31
concepts:
  - "Smart contract security surveys"
  - "Smart contract vulnerability detection"
  - "Smart contract verification"
---

# Piantadosi 2022 - SLR on Functional and Security Issues in Smart Contracts

## Sintesi

Systematic literature review sugli approcci per rilevare bug funzionali e vulnerabilita di sicurezza negli smart contract.

## Contributo principale

- Inquadra smart contract come software immutabile, quindi difficile da correggere dopo deploy.
- Raccoglie approcci per trovare bug e vulnerabilita funzionali e di sicurezza.
- Collega vulnerabilita a proprieta come access control, availability, confidentiality, integrity e non-repudiation.

## Metodo / approccio

- Systematic literature review
- Taxonomy

## Vulnerabilita menzionate

- SWC-100
- SWC-101
- SWC-102
- SWC-103
- SWC-104

## Collegamenti concettuali

- [[Smart contract security surveys]]
- [[Smart contract vulnerability detection]]
- [[Smart contract verification]]

## Evidenza estratta automaticamente

- Pagine PDF: 31.
- Fonte grezza: `raw/papers/Softw Pract Exp - 2022 - Piantadosi - Detecting functional and securityÔÇÉrelated issues in smart contracts  A systematic.pdf`.
- Abstract rilevato: Blockchainisaplatformofdistributedelaboration,whichallowsuserstopro- vide software for a huge range of next-generation decentralized applications without involving reliable third parties. Smart contracts (SCs) are an impor- tantcomponentinblockchainapplications:theyareprogrammaticagreements among two or more parties that cannot be rescinded. Furthermore, SCs have an important characteristic: they allow users to implement reliable transac- tions without involving third parties. However, the advantages of SCs have a price.Likeanyprogram,SCscancontainbugs,someofwhichmayalsoconsti- tutesecuritythreats.WritingcorrectandsecureSCscanbeextremelydifficult because, once deployed, they cannot be modified. Although SCs have been recentlyintroduced,alargenumberofapproacheshavebeenproposedtofind bugsandvulnerabilitiesinSCs.Inthisarticle,wepresentasyste...
- Conclusione rilevata: Accesscontrol Availability Confidentiality Integrity InteractionbetweenSCs Non-repudiation Other SWC-100 Functiondefaultvisibility. Functionaresettopublicbydefault.Ifadeveloperdoesnotchangeits visibility,theattackercanmakeunauthorizedchanges. ✓ SWC-101 Integeroverflowandunderflow. Anarithmeticoperationgeneratesanoutputthatisoutoftherangeof therepresentablenumber(bothfortheupperlimitandforthelower limit). SWC-102 Outdatedcompilerversion. Thecompilerversionistooold. ✓ SWC-103 Floatingpragma. Contractsaredistributedwithadifferentcompilerversionand differentflagsofthosetested. ✓ SWC-104 Uncheckedcallreturnvalue. Thecallreturnvalueisnotcheckedandt...

## Domande aperte

- Come si sovrappone questa tassonomia con survey piu recenti?
- Quali approcci coprono bug funzionali oltre alle vulnerabilita security?

## Stato ingest

- Prima passata completata su titolo, abstract, conclusione e segnali metodologici principali.
- Da approfondire in una seconda passata: dataset, metriche, baseline, tool confrontati e minacce alla validita.

## Seconda passata - valutazione sperimentale (2026-05-17)

| Campo | Dettaglio |
|---|---|
| Tipo di contributo | SLR |
| Dataset / corpus | 1,800 articoli iniziali, 68 studi primari selezionati; analisi di dataset/tool pubblici e baseline usate. |
| Metriche | Reproducibility, disponibilita dataset/tool, copertura vulnerabilita, tecnologie, linguaggi e baseline. |
| Baseline / confronti | Mappa baseline frequenti: Oyente, Securify, Mythril, ZEUS, Remix, SmartCheck, MAIAN, ContractFuzzer, Slither, ReGuard, KEVM. |
| Vulnerabilita coperte | Appendice SWC-100..SWC-136 e vulnerabilita non allineate al catalogo SWC. |
| Limiti / minacce alla validita | SLR soggetta a minacce di search/selection/labeling; osserva che solo circa meta dei paper usa dataset pubblici. |

### Implicazioni per il corpus

- Questa scheda ora puo essere confrontata nella [[Matrice comparativa dei paper smart contract security]].
- I dettagli su dataset e replicabilita confluiscono in [[Dataset per smart contract vulnerability detection]].
- Metriche e baseline confluiscono in [[Metriche e baseline nei detector ML per smart contract]].

