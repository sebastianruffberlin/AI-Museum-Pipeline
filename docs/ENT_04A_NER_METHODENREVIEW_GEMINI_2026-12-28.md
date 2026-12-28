# ENT_04A – Methodenreview, Zweitmeinung und weiterer Untersuchungsplan
Stand 28.12.2026. Roadmap 2.4a. Arbeitsdokument, keine Produktionsfreigabe.

## 1. Zweck und Quellenstatus
Konsolidierung des bisherigen NER-Piloten, des an Gemini übergebenen Wissenspakets, der ersten Zweitmeinung und der zehn vertiefenden Rückfragen samt Antworten. Gemini hatte in Runde zwei ausdrücklich keinen Live-Webzugriff; Modellkarten, Lizenzangaben, konkrete Benchmarks und Hardwareprognosen aus beiden Antworten sind daher nicht unabhängig bestätigt. Empfehlungen von ChatGPT sind Vorschläge, keine expliziten Einzelentscheidungen Sebastians. Keine Änderung der Produktionspipeline.
Vorarbeiten: ENT_04A_GL01_2026-12-28.md, ENT_04A_GL02_METHODENPRUEFUNG_2026-12-28.md, ENT_04A_GL03_BEFUND_2026-12-28.md (Commit 0330829c7aaa457885a4d293769e9b8833ab45cb).

## 2. Ziel und Abgrenzung
Stadtmuseum Berlin: ca. 4,6 Mio. Objekte, 40 Teilsammlungen, 300.000 digitale Datensätze, 100.000 online. NER als Grundlage für Suche, Facetten, Objektverknüpfungen, GraphRAG, spätere Provenienz- und Quellenverknüpfung. ENT_04A ausschließlich explizite wortgetreue Fundstellen in originalen Metadaten; ENT_04B später breiteres Textuniversum einschließlich KI-Texte und externer Quellen. Entity Linking, Resolution, Normalisierung, Relationen und implizite Wissensanreicherung getrennt. Keine Überschreibung originaler Daten.
ENT_00: 1898 Pilotobjekte. ENT_01A: 622 unterschiedliche Datierungswerte, 601 HeidelTime-Tags, 681 Python-Slots aufgelöst, 197 leer, 11 ungelöst (MM.YYYY); unterschiedliche Zählgrößen, Museumsgrenzen erhalten. ENT_03A: 1647 semikolon-strukturell passende, 251 unklare Fälle; Struktur kein Goldstandard. Originale GND/GeoNames-IDs noch ausstehend.
Infrastruktur: OpenSearch, Qdrant, Neo4j, PostgreSQL, hybride Suche. Hetzner 2 vCPU/22 GB, ein Inferenzthread, Datenvolume /mnt/HC_Volume_106407061; Rootpartition knapp. GND-Indizes Personen 6565292, Organisationen 1573108, Orte 334696, Sachbegriffe 207505; Berliner Straßen 16720, Geodaten 174.

## 3. Vier Erkennungsphilosophien
1. Regeln/Gazetteers: Aho-Corasick, typenspezifische GND-Wörterbücher, Straßen, Regex, OpenSearch fuzzy. Eigenständiger Kandidatenpfad, Linking getrennt.
2. Klassisches fest trainiertes NER: SBB/sbb_ner, 13fragments/ner-german-historic-large, flair/ner-german-large. Neu vorgeschlagen hmbert/flair-hipe-2022-hipe2020-de; vor Aufnahme Existenz, tatsächliche Labels, Lizenz, Loader prüfen. HIPE-Datensatzschema nicht mit Checkpoint-Fähigkeiten verwechseln; flache BIO-Tagger können nicht ohne Weiteres verschachtelte Spans liefern.
3. Schema-gesteuertes Zero-Shot-NER: fastino/gliner2-multi-v1, fastino/gliner2.5-multi-v1, VAGOsolutions/SauerkrautLM-GLiNEREL-314m, knowledgator/gliner-relex-multi-v1.0, urchade/gliner_multi-v2.1, numind/NuNER_Zero. Neu vorgeschlagen VAGOsolutions/SauerkrautLM-GLiNER (reines NER, GL05 nach Modellkartenprüfung).
4. Generative Extraktion: NuExtract 2 und 3, Qwen, Gemma, GPT. Beide NuExtract-Generationen behalten, kleinere Modelle wirtschaftlich interessant. GPU für größere Modelle. UniversalNER, GoLLIE, InstructUIE nur Literatur-/Reservekandidaten, keine automatische Erweiterung.
Fine-Tuning/Distillation ist nachgelagerte Optimierung der Modellansätze, kein fünfter Erkennungspfad.

## 4. Schema und Bewertung
13 Klassen: PERSON, ORGANISATION, UNTERNEHMEN, ORT, STRASSE_PLATZ, ADRESSE, BAUWERK, EREIGNIS, VERANSTALTUNG, ZEIT, WERK, PRODUKT, MARKE. Namen statt Gattungen, Berufsbezeichnungen oder Materialien; konkrete Materialhandelsnamen können Marken sein. Fragmente in strukturierten Namensfeldern berücksichtigen. Verschachtelung und begründete Mehrfachtypen zulassen.
Keine voreilige Zusammenlegung. Zusätzlich vorgeschlagene Auswertungshierarchie: AGENT (Person, Organisation, Unternehmen), LOCATION (Ort, Straße/Platz, Adresse, Bauwerk), EVENT (Ereignis, Veranstaltung), CREATION (Werk, Produkt, Marke; rein analytische Sammelgruppe), TEMPORAL (Zeit). Familien/Dynastien, historische Staaten, militärische Einheiten, Parks und metonymische Namen als Guideline-Grenzfälle klären. Grobklassenschema als eigener Inferenzarm erst später; post-hoc Mapping ist nicht dasselbe.
Strict = Objekt/Feld/Typ/Start/End exakt. Type-agnostic = exakte Grenzen ohne Typ, Hierarchie = exakte Grenzen und Oberklasse. Relaxed = typgleiche überlappende Spans mit deterministischem One-to-one-Matching; endgültige Regel noch festlegen. Bei Mehrfachtypen nicht einfach Differenz zweier F1-Werte als Fehleranzahl interpretieren. Fehler getrennt: falscher Typ, zu kurz/lang, Überlappung, verschachtelt, fehlend, zusätzlich. Klassisches NER auf gemeinsamen Kern PER/LOC/ORG abbilden, MISC separat; LOC eng und breit ausweisen, ORG inkl. Unternehmen. Vollschema-Abdeckung zusätzlich, nicht als fairer Kernvergleich ausgeben.

## 5. Versuchsdesign und bisherige Ergebnisse
TOP10 = zehn besonders metadatenreiche Objekte aus 1898, 19 Originalfelder, SHA256 9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add. 525 eindeutige Referenzspans aus vorläufiger LLM-Annotation inkl. verschachtelter und Markenebene. Nicht menschlich validiert, nicht repräsentativ. TOP10 ausdrücklich exploratives Dev-Set, keine unabhängige Leistungsschätzung.
Feldmodus vs. Kontextmodus mit Feldbezeichnungen, 64/16, 128/32, 256/64 Wortfenster/Überlappung. Deutsch/Englisch, kurze/spezifische Labels und Beschreibungen soweit nativ unterstützt. Floor .3, post-hoc Schwellen .3 bis .9. Exakte Originaloffsets, Treffer außerhalb Feldern separat, Deduplikation mit max score. Tokenizer-Längen/Trunkierung prüfen. Nachträgliche Filterung kann bei Decoderkonkurrenz von neuer Inferenz abweichen. Modellkonfidenzen nicht direkt vergleichbar.
GL01: GLiNER2 DE Feld 835 Treffer/406 TP/59.7% F1/110s; Kontext 872/415/59.4%/60s; relaxed 435 bzw.442. Bei .7 ca.67.9 bzw.66.4%. Marken schwach, generische Produkte FP.
GL02/GL25/GL03: folgende Tabelle beste Schwelle je Variante (F1 bei .3; beste Schwelle; Treffer; TP; bestes F1). Alle Micro-F1 gegen 525, gerundet.
| Modell | Variante | F1 .3 | Schwelle | N | TP | F1 |
|---|---|---:|---:|---:|---:|---:|
| GL2 | de_desc Feld |61.7|.7|452|331|67.8|
| GL2 | de_desc Kontext |60.9|.7|489|343|67.7|
| GL2 | en_labels Feld |58.6|.7|454|325|66.4|
| GL2 | en_labels Kontext |61.3|.6|546|369|68.9|
| GL2 | en_desc Feld |58.9|.6|569|353|64.5|
| GL2 | en_desc Kontext |62.9|.6|532|360|68.1|
| GL2 | en_desc_short Kontext |59.4|.6|565|360|66.1|
| GL2.5 | de_desc Feld |52.1|.7|488|282|55.7|
| GL2.5 | de_desc Kontext |50.9|.6|606|321|56.8|
| GL2.5 | en_labels Feld |50.7|.5|549|286|53.3|
| GL2.5 | en_labels Kontext |52.7|.5|562|312|57.4|
| GL2.5 | en_desc Feld |50.8|.6|549|288|53.6|
| GL2.5 | en_desc Kontext |50.5|.6|595|308|55.0|
| GL2.5 | en_desc_short Kontext |48.5|.7|604|297|52.6|
| SauerkrautEL | en_labels Feld |51.8|.5|371|246|54.9|
| SauerkrautEL | en_labels Kontext |53.7|.4|492|277|54.5|
| SauerkrautEL | de_labels Kontext |53.8|.5|422|270|57.0|
| SauerkrautEL | en_specific Kontext |54.2|.5|383|248|54.6|
| SauerkrautEL | en_labels_short Kontext |49.1|.6|374|225|50.1|
| SauerkrautEL | en_labels_long Kontext |56.1|.4|381|258|57.0|
| Relex | en_labels Feld |55.4|.6|442|288|59.6|
| Relex | en_labels Kontext |55.2|.4|441|268|55.5|
| Relex | de_labels Kontext |51.2|.5|468|271|54.6|
| Relex | en_specific Kontext |55.7|.3|562|303|55.7|
| Relex | en_labels_short Kontext |51.3|.6|484|294|58.3|
| Relex | en_desc_short Kontext |54.9|.3|506|283|54.9|

Bestwerte: GL2 P67.6/R70.3/F1 68.9; Relex P65.2/R54.9/F1 59.6; GL2.5 P55.5/R59.4/F1 57.4; SauerkrautEL P64.0/R51.4/F1 57.0. Relex spezifisch 606/1087=55.7498%, direkt auf eine Nachkommastelle 55.7, frühere 55.8 Rundungsabweichung. Keine Rangliste außerhalb TOP10.
Fenster: Sauerkraut 676 vs 451 Treffer bei 64 vs 256, Relex 883 vs 547 bei 64 vs 128. Mehr Treffer nicht automatisch besser. GL03 asymmetrische Varianten (K256 nur Sauerkraut, Beschreibungen K64 nur Relex). Vergleich gemeinsamer Arme separat. Laufzeiten aus Rohdaten nachtragen.
GL2.5 Rückstand: AutoExtractor und Overlap allow nach bisherigem Implementierungsstand, am Code/Laufmetadaten verifizieren. Gemini zog Flat-Decoder-Hypothese unter dieser Voraussetzung zurück. Andere Hypothesen: Trainingsmix, Boundary-Prediction vs dichte Span-Enumeration, Labelencoding, Kalibrierung, Trunkierung. Herstellerbenchmark-Aussagen nicht verifiziert. Joint NER+RE kann positiven oder negativen Transfer haben; Vergleich unterschiedlicher Basisencoder beweist keinen kausalen RE-Effekt.

## 6. GL04 Betriebsbefund
Beide Modellgewichte heruntergeladen, venv torch 2.8.0+cpu/gliner 0.2.31/transformers 5.27.1. Beide vor Smoke-Test gescheitert: Offline-Loader benötigt zusätzliche Tokenizer der Basisencoder. Multi21 microsoft/mdeberta-v3-base, Snapshot 443d26d654e0324125a96bebd8e796c14ff2efe6; NuNER microsoft/deberta-v3-large, Snapshot c90187673f464518dca09f41689184ed6976242c. Tokenizer-Vorbereitung scheiterte anschließend an fehlendem protobuf, TikToken-Fehler nur Fallback. Vorgeschlagene Korrektur protobuf==7.37.1 installieren, AutoConfig/AutoTokenizer beider Encoder online cachen und offline verifizieren, Runner erneut starten. Erfolg noch nicht bestätigt. Keine NER-Ergebnisse aus fehlgeschlagenem Lauf ableiten. GL04-Code noch nicht im Repo bestätigt; native NuNER-Kompatibilität und Fragment-Merging prüfen, Rohspans erhalten. Keine Änderung des Testbestands.

## 7. Auswertungsausbau und Komplementarität
Je Modell/Variante/Schwelle/Klasse: N, TP, FP, FN, P/R/F1, Support, Macro und Micro, PR-Kurve, Laufzeit je Objekt/1000 Wörter, RAM, Initialisierung, Tokenisierung, verworfene Spans. PR-AUC/AP nur mit dokumentierter Berechnung; bei Floor .3 abgeschnittene Kurve nicht als vollständige schwellenunabhängige AUC ausgeben. Entitätslängen 1–3, 4–8, >8 Wörter; nested vs flat; Fehler pro Feld. Vergleich gleicher Konfigurationen und separat optimierter Dev-Konfigurationen.
Für jedes Modell TP-Menge T_i auf gleicher Referenz:
- Unique TP = T_i minus Vereinigung aller anderen.
- Oracle Recall = Größe der Vereinigung aller T_i / N_ref. Nur theoretische Obergrenze des Recall bei Auswahl vorhandener korrekter Kandidaten, kein erreichter Ensemble-F1.
- Marginal Recall Gain relativ zu expliziter Basismenge S = |T_i minus S| / N_ref.
- Paarweiser Jaccard auf TP und zusätzlich auf allen Vorhersagen; leere Mengen separat.
- Union-P/R/F1 inklusive aller FP; Leave-one-out, paarweise Kombinationen, Klassen/Feld-spezifische Gewinne, Kosten je zusätzlichem TP.
- Kandidaten außerhalb vorläufiger Referenz nicht als sicher falsch interpretieren; zur Adjudikation markieren.
- Fusionsoptionen: Regeln, klassenspezifische Priorität, kalibrierte Scores, logistische Regression/LightGBM auf Spanfeatures. Keine Meta-Modell-Optimierung auf finalem Testset.
Hypothetisches Beispiel: GL2 369 TP, zweites Modell 300 TP, Schnitt 250, Union 419/525=79.8% statt 70.3%. Nicht gemessen.

## 8. Gazetteer-Design
Gemini präzisiert: kein pauschaler Ausschluss von Personen, sondern Warnung vor ungefilterten Millionen Namen. Varianten: Aho-Corasick als unabhängiger Scan, kompakter Trie/FST (marisa-trie/Rust fst als Kandidaten, kein identischer Algorithmus), OpenSearch-Batchabfrage von regelbasierten Kandidatenphrasen. Typenspezifische Wörterbücher, bevorzugte/alternative Namen, Namensreihenfolge, geografische/berufliche/zeitliche Filter soweit tatsächlich indexiert. Filter nicht als harte Wahrheit: fehlende GND-Metadaten dürfen nicht automatisch alle relevanten Personen ausschließen. Mehrwortpräferenz im Freitext, Einwortnamen in Namensfeldern zulassen. Wortgrenzen, Großschreibung, Frequenz-/Stoppwortfilter, Ausnahmen AEG/BVG/DDR. Historische Normalisierung nur kontrolliert, Originaloffset-Mapping, keine pauschalen th/ph-Ersetzungen ohne Fehlerprüfung. Speicherbedarf, Buildzeit, Scanzeit, Abdeckung und FP empirisch messen. Straßen/Bauwerke als einfacher Start, Personen und Organisationen als eigenständige Arme. Gazetteer ohne kalibrierten Score nicht als Konfidenz 1.0 interpretieren. Fairer Vergleich auf abgedeckten Klassen plus Vollschema-Abdeckung.

## 9. Generative Extraktion
Wortgetreue Strings, Feld-ID, Typ, optional unmittelbarer linker/rechter Kontext; keine LLM-Zeichenarithmetik. Deterministisches Alignment, mehrfach vorkommende Strings nicht blind per str.find zuordnen. Mehrdeutige Offsets separat protokollieren; verschachtelte Spans unabhängig abgleichen. JSON-Grammatik garantiert Syntax, nicht Quelltreue. Nicht vorhandene Strings hart verwerfen, keine Fuzzy-Reparatur. Halluzinations-/Verwerfungsrate, Kosten/1000 Objekte und Laufzeit zusätzlich. NuExtract 2/3 Modellkarten, verbatim-string, Thinking-Parameter, Lizenzen und tatsächliche Deutschleistung prüfen. Generative Modelle als eigenständiger Extraktionspfad testen, nicht nur Judge.

## 10. Referenz und unabhängige Validierung
Gemini empfiehlt Dev 40 inkl TOP10, Test 60–80, geschichtet nach Teilsammlung, Länge, Epoche, Gattung, Texttyp, Erschließungsqualität, seltenen Klassen. Zahlen sind Vorschlag, Stichprobengröße nach Support und Aufwand bestimmen. Explorative vier Ansätze auf TOP10 zuerst bleibt vertretbar, aber kein Modell allein wegen schlechter Übereinstimmung mit LLM-Referenz endgültig ausschließen.
Pooling aller vier Ansätze, menschliche Adjudikation, zusätzliche vollständige Blindannotation (Gemini schlägt 20% vor), Pooling-Blind-Spot-Rate messen. Unabhängige Doppelannotation einer Teilmenge, Span-F1/Agreement, klare Guidelines und Curation. INCEpTION als Werkzeug prüfen (nested spans); keine ungeprüfte Produktentscheidung. Testset vor Modell-/Schwellen-/Fusionsoptimierung sperren. Menschliche Prüfung darf auch von allen Modellen übersehene Entitäten ergänzen. Unbekannte Referenzqualität transparent.

## 11. Spätere Optimierung
Fine-Tuning-Arme als Vorschlag: T0 Zero-shot, T1 ca.2000 Silver-Objekte, T2 ca.200 Gold-Objekte, T3 Silver dann Gold. Gleicher unabhängiger Gold-Test, Lernkurven und Klassen-Support, keine Testdaten im Training. Full FT/LoRA/PEFT für konkrete Fastino-Version prüfen. Gemini relativiert 80–88% F1 als Hypothese, nicht Zielgarantie; 16–24GB VRAM/15–60min ebenfalls nicht belastbar. Keine Trainingsfreigabe.
Kaskade: Regeln/Gazetteer, klassisches NER, Zero-shot liefern Kandidaten. Routing nicht nur nach Konfidenz, weil stille FN keinen Score haben. Signale: Modell-Dissens, Gazetteer ohne NER-Treffer, Entitätsdichte relativ zu Feld/Länge, Namensmuster, unklare strukturierte Felder, Provenienz. LLM darf zusätzliche Entitäten suchen und Kandidaten prüfen. Router-Ziel tatsächlicher Netto-Qualitätsgewinn (auch FP berücksichtigen), Cost-Quality-Kurve mit Anteil eskalierter Felder/Objekte, F1/Recall/Precision und Kosten. Zufallsstichprobe nicht eskalierter Fälle zur Blindspot-Messung. Gemini-Prognose 70–85% Gewinn bei 15–25% Kosten nicht belegt. Produktionskosten aus gemessenem Durchsatz repräsentativer Daten ableiten, nicht aus TOP10 linear extrapolieren; 5–10 EUR Behauptung nicht übernehmen.

## 12. Literaturhinweise aus Gemini (noch zu verifizieren)
Nadeau & Sekine 2007 NER Survey; Shang et al. 2018 AutoNER; Zhong & Chen 2021 PURE; Eberts & Ulges 2020 SpERT; Ehrmann et al. 2020 HIPE; SemEval 2013 Task 9/nervaluate; Zaratiana et al. 2024 GLiNER; Zhou et al. 2023 UniversalNER; Sainz et al. 2024 GoLLIE. Keine dieser Referenzen wurde in diesem Dokument unabhängig bibliografisch geprüft. Insbesondere keine kausale Aussage zu Joint-Training oder konkrete Lernkurve daraus ableiten.

## 13. Reihenfolge und Abnahmepunkte
1. GL04 technische Reparatur, beide Smoke-Tests und vollständige Ergebnisarchive; Modellrevisionen und Abhängigkeiten dokumentieren.
2. GL05 ausschließlich reines SauerkrautLM-GLiNER nach Prüfung von Modellkarte, Lizenz, Loader; optional bei fehlender Eignung begründet streichen.
3. Gesamtauswertung Ansatz 3 nach Abschnitt 7, GL25 Loader/Overlap prüfen, Rohdaten erhalten. Kein weiterer allgemeiner Zero-shot-Modellzoo ohne konkrete Lücke.
4. Ansatz 2 auf TOP10: drei vereinbarte Modelle plus HIPE-Kandidat nach Verifikation, gemeinsames Labelmapping und native Ausgabe.
5. Ansatz 1 auf TOP10: Wörterbuchpfade und Regeln, Speicher-/Qualitätsmessung.
6. Ansatz 4 auf TOP10: spezialisierte und allgemeine generative Modelle.
7. Gemeinsame Auswertung aller vier Pfade, Referenz-Adjudikation und unabhängiges Dev/Test-Design; keine Produktionsentscheidung allein aus TOP10.
8. Gesperrter Entscheidungsbenchmark, erst danach Ensemble/Kaskade/Fine-Tuning und Produktionskosten.
Offen: GL04 Erfolg, GL05/HIPE Verifikation, vollständige Klassen-/Fehler-/Laufzeitanalyse, Referenzqualität, GND-Feldverfügbarkeit, Lizenzprüfung, konkrete Hardware- und Annotationsplanung. Diese Dokumentation ist eine konsolidierte Arbeitsgrundlage, keine Freigabe zur Ausführung aller Vorschläge.
