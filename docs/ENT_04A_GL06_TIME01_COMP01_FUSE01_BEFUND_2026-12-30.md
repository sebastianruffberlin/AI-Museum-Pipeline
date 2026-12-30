# ENT_04A – GL06, TIME01, DICT03, COMP01, FUSE01: Befund und CASC01-Start (30.12.2026)

**Aktualisierung 30.12.2026:** [CASC01-Gesamtbefund, GOLD100 und GOLD03-Brückenpilot](ENT_04A_CASC01_GOLD03_BEFUND_2026-12-30.md). CASC01 abgeschlossen; die neue Referenzstichprobe ist ausgewählt, der API-Brückenpilot 3/3 PASS. Vollständige Annotation, menschliche Prüfung und unabhängige Bewertung stehen aus. Die folgenden älteren Statusangaben bleiben historisch erhalten.


## Daten, Integrität, Scope
Hetzner-Ergebnisarchiv SHA256 ed2b91b588bb90e8d85f6a8f4a5465af9304c8fbb493f74b258751a6812dc4c0, CRC geprüft. Alle vier COMPLETE.json erfolgreich (GL06 GL2/Sauerkraut, TIME01, DICT03). TOP10 eingefroren mit 19 Feldern je Objekt, 190 alphanumerisch befüllte Felder, 525 exakte Referenzspans inkl. Nesting/Marken, 315 aggregierte Kernspans. **Explorative LLM-Proxyreferenz, nicht unabhängiger Goldstandard.** COMP/FUSE auf tatsächlichem Hetzner-Export und vorhandenen GL02/03/04/05/25, BERT01, LLM01, NuExtract R2, DICT03/TIME01/GL06 ausgeführt; keine Simulation. GL01 nicht nochmals gewertet (gleiche Modellfamilie GL02). Fine = exakter Span + feinste Klasse; Relaxed = 1:1 gleichklassige IoU >=0,5; Core = PER/LOC_ALL/ORG_ALL (spezifische Typen bewusst aggregiert).
 
## GL06
| Arm | raw floor 0,3 | n bei 0,5 | Treffer | P | R | Exact F1 | Relaxed F1 | Sekunden / 10 | Calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GL2 alle | 801 | 597 | 360 | 60,30% | 68,57% | 64,17% | 67,56% | 107,0 | 211 |
| GL2 4 Gruppen | 1251 | 921 | 366 | 39,74% | 69,71% | 50,62% | 53,67% | 329,6 | 844 |
| GL2 einzeln | 2616 | 1966 | 398 | 20,24% | 75,81% | 31,95% | 34,04% | 998,3 | 2743 |
| Sauerkraut alle | 1035 | 691 | 239 | 34,59% | 45,52% | 39,31% | 41,45% | 64,4 | 211 |
| Sauerkraut nur Bauwerk | 82 | 58 | 27 | 46,55%* | -- | -- | -- | 39,9 | 211 |

*Nur Bauwerke gegen 42 Bauwerksreferenzen: F1 54,0%, Recall 64,29%. GL2 alle: 21/42 und F1 50,60%; Sauerkraut alle: 32/42 und F1 60,95%. Keine Vollschema-Rangfolge für Bauwerks-Spezialarm. Group/Singles in diesem Setup keine sinnvollen Hauptpfade; höherer Recall geht mit Fehlalarmen und massivem Mehrbedarf einher. 
Schwellen-Sweep 0,3/0,4/0,5/0,6/0,7/0,8/0,9: GL2 alle 57,16/61,09/64,17/64,83/65,78/65,49/63,12% Exact F1. Klassenweise optimal auf **derselben** TOP10-Referenz: alle 500 Vorhersagen/361 Treffer, P72,20/R68,76/F1 70,44%; Gruppen 64,55%, Single 43,38%, Sauerkraut alle 49,10%. Das ist eine optimistische In-Sample-Grenze (kein Vergleichssieg über Gemma 69,93 auf unabhängigen Daten). Beispiel TOP10-Schwellen bei GL2 alle: ORT/PERSON 0,8, ZEIT/ORGANISATION/BAUWERK 0,4, Straße 0,3, Marke/Werk 0,6, Produkt/Unternehmen 0,9. Seltene Klassen besonders instabil. Keine Übernahme vor Gold. 

## TIME01
Zwei XML-Fehler (Schlagworte mismatched tag, Beschreibung invalid token / unescaped ampersand) ausschließlich nachbearbeitet; Original XML + ursprüngliche Fehler-JSON erhalten; TIMEX-Tags beibehalten, übrige XML-Sonderzeichen maskiert, exakte Originaltextrekonstruktion/Offsetprüfung erfolgreich. Kein erneuter Modelllauf (nur Smoke+Aggregation). Reparierte TIME01 116 HeidelTime-Spans (+7), Regex 88, null Fehler, Zeitmessung beider reparierter Calls unbekannt (nicht als 0 gewertet); übrige gemessene HT-Zeit 110,8 s.
| Arm (8 Freitextfelder, 115 Referenzspans) | n | Treffer | P | R | Exact F1 | Relaxed F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GL06 GL2 alle .5 | 102 | 88 | 86,27% | 76,52% | 81,11% | 90,32% |
| HeidelTime | 116 | 69 | 59,48% | 60,00% | 59,74% | 71,86% |
| Python Regex | 88 | 58 | 65,91% | 50,43% | 57,14% | 69,95% |
GL06+HT union 91/115, F1 71,37%; GL06+Regex 94/115, F1 76,42%; Union aller 97/115, F1 70,29%. HT 3 und Regex 6 zusätzliche Referenzspans gegenüber GL2. Keine automatische Union; Nutzen für normalisierte Jahre/Zeiträume nicht Gegenstand der NER-Evaluation. 

## DICT03
Hetzner-Replay bestätigt den Offlinebefund exakt: raw NER 2395/176 (P7,35%,R55,87%); typed 883/176 (P19,93%,R55,87%); typed_strict 610/156 (P25,57%,R49,52%). Sachbegriffe separat. Keine GND-ID-Entscheidung durch bloßen Treffer.

## COMP01 (Core; Methodengruppen sind nicht gleich groß)
| Gruppe | n | Matches/315 | P | R | F1 | nur in dieser Gruppe gefundene Referenzspans |
|---|---:|---:|---:|---:|---:|---:|
| GL-Union | 1009 | 285 | 28,25% | 90,48% | 43,05% | 10 |
| Flair+SBB | 349 | 250 | 71,63% | 79,37% | 75,30% | 0 |
| DICT typed | 883 | 176 | 19,93% | 55,87% | 29,38% | 14 |
| LLM-Union | 415 | 246 | 59,28% | 78,10% | 67,40% | 4 |

BERT hier bewusst Flair+SBB, nicht sämtliche klassischen Arme. GL/LLM gruppenweise Union der im Skript verfügbaren Feldvarianten; dadurch Recall-Hypothese, kein fairer Einzelmodell-Rang. Pairwise Referenzüberschneidungen GL/BERT 246, GL/DICT 157, GL/LLM 240, BERT/DICT 154, BERT/LLM 215, DICT/LLM 141. Flair allein Core-F1 74,96%, SBB 71,72%. Null exklusive Kernmatches innerhalb dieses breiten Pools heißt nicht nutzlos: BERT als unabhängiges, präzises Stützsignal und Kostenalternative. DICT 14 exklusive aktuelle Pooltreffer; vorherige DICT02-Zahl 7 bezieht sich auf anderen Pool, nicht als Widerspruch interpretieren. 

## FUSE01
| Arm | Fine P | Fine R | Fine F1 | Core F1 |
|---|---:|---:|---:|---:|
| GL02 en_labels Feld .5 (Baseline) | 59,14% | 70,29% | 64,23% | 71,17% |
| GL06 Gruppen | 39,74% | 69,71% | 50,62% | 58,96% |
| naive Fast-Union | 15,87% | 86,48% | 26,82% | 33,57% |
| Konsens >=2 unabhängige Stützen | 48,89% | 62,67% | 54,93% | 74,59% |
| Baseline+Konsens (vorab definierter CASC-Arm) | 43,22% | 78,29% | 55,69% | 68,67% |
| Baseline/Gruppen-Schnitt+Stütze | 45,82% | 77,33% | 57,55% | 70,91% |
| Baseline+Konsens+Gemma retrospektive union | 42,25% | 83,05% | 56,01% | 68,58% |

Fast-Union umfasst GL, Wörterbuch und Zeitmethoden, BERT unterstützt feine Kandidaten über Core, keine willkürliche Feintyp-Zuweisung. Bei Kernklassen allein Fast-Union+BERT 291/315 (R92,38%), +Gemma 296/315 (R93,97%), P20,27% bei letzterer. Keine fertige Fusion verbessert das fein typisierte Einzelmodell ohne Precision-Filter. Eine naive Union ist nur ein Recall-Kandidatenpool. Die feine Konsens-Baseline ist absichtlich Recall-orientiert und **schwächer** als GL02 allein; CASC muss sich auch gegen GL02 64,23% sowie Gemma 69,93% und die erst noch zu validierende GL06-Schwellenhypothese prüfen lassen. Eine Auswertung zusätzlich vom GL02-only Startpunkt ist vorbereitet (private baseline_gl02.jsonl, unveränderte Kandidaten).

## CASC01 konkrete Durchführung
Jobplan auf echtem COMP/FUSE-Ergebnis: 40/190 priorisierte Felder (21,05%), 2080 deduplizierte Kandidaten, max. 183/Feld, 5 Felder >100. Router vor Referenz-Auswertung festgelegt (Dissens, Spezialklassen, Länge); ex post enthalten die ausgewählten Felder 426/525 Referenzspans und 705/951 baseline-Spans (326 richtige). Kandidatenpool dort 360/426 Referenzmatches. Ein fiktiv perfekter Judge seiner Kandidaten plus unveränderte übrige Baseline hätte 445/525, 606 Vorhersagen, F1 78,69%; kein beobachtetes LLM-Ergebnis. Dichteauswahl nicht als zufälliger 21%-Produktionsanteil interpretieren.
Anpassung gegenüber erstem Codepaket: fünf sehr große Felder packweise max. 90 IDs, jedes Paket erhält vollständigen Originaltext, kein Kandidat verworfen; Ausfall eines Teils lässt den gesamten Feldjudge scheitern, Baseline bleibt in Evaluation. 40 Judge- und 40 unabhängige Recall-Feldaufträge, max. 86 physische Calls plus Smoke; striktes JSON-Schema und ID-/Offsetvalidierung, exakter R1-Wrapper/Modell/Version, 12 CPU-Threads/12288 ctx, gemeinsamer Lock. 5 lokale Unit-Tests, darunter Batch/Fault, Syntax und echte 40 Jobs validiert. Inferenz auf Netcup **noch nicht gestartet/verifiziert**. 
Privates Start-ZIP SHA256 4c5d4c30a84492c091b201d9eb75c7d9d10108561bdb1c5a39d6467fe325bb4e; privates COMP/FUSE-Archiv SHA256 57c3792440c564eb31539f994732577e3cd833f7337594d7f029e57eac1af4de. Kandidaten, Objekttexte, Referenz und Jobplan nicht ins Repo; nur aggregierte Befunde. 
Nach CASC gemeinsames Gemini/Claude-Gesamtreview, dann Goldstandard mit unabhängigen menschlich überprüften Referenzspans auf getrenntem repräsentativem Sample, dann Entscheidung/Vollauf. Keine DB-Änderung, kein weiterer Modellbenchmark oder neuer Modellbezug jetzt.
