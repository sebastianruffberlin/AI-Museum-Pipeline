# ENT und Objekt-QA – Gesamtstand und Übergabe (02.01.2027)

**Historischer Zwischenstand vor LINK06.** Dieser Bericht bleibt als Mess- und Arbeitsprotokoll erhalten. Offene Anschlussaufträge und damalige Statusangaben sind durch den [Pilotabschluss und aktuellen Arbeitsstand](ENT_STATUS_2027-01-02_FINAL.md) supersediert: 2.4a/2.4b und LINK_FINAL01 abgeschlossen, 2.4c pausiert, QA11–16 läuft. Ergänzt und aktualisiert den [Stand vom 01.01.2027](ENT_STATUS_2027-01-01.md), der die Vorarbeiten seit 30.12. dokumentiert, sowie die [2.4b-Quellenentscheidung und Vollständigkeitsprüfung](ENT_04B_QUELLEN_AUDIT_2027-01-01.md). Stand nach übermittelten Betreiber-Logs und geprüften privaten Ergebnisarchiven, keine erneute Live-Infrastrukturabfrage. Keine Objekttexte, Inventarnummern, Rohantworten, privaten Zugangsdaten oder Normdaten-Einzellabels in diesem öffentlichen Repository.

## 1. Status und nächste Entscheidungen

| Arbeitsblock | Stand | Anschluss |
|---|---|---|
| 2.1 / 2.3 Original-Akteure und Orte | frühere Pilotarbeit, Originalexport mit IDs/Rollen offen | vorhandene Identitäten vorrangig erhalten |
| 2.2 strukturierte Datierungen | Python-Forschungsbefund abgeschlossen | deterministische Normalisierung getrennt von NER |
| SILVER100 | fertig, 100 Objekte, 1.783 akzeptierte/19 ambige Fundstellen | KI-Silver, kein menschliches Gold; BENCH100 nicht durchgeführt |
| 2.4a FULL01 | **abgeschlossen mit Ausschlüssen** | keine erneute NER |
| 2.4a LINK01–05 R2 Hetzner | algorithmische Kandidatensuche und Reranking abgeschlossen | keine erneute breite Suche |
| 2.4a LINK05 R2 Netcup | **100er-Qwen-Judge gestartet**, Abschluss nicht gemeldet | Ergebnis auswerten, dann selektiv skalieren |
| 2.4b R2 Hetzner | Baseline für 10.769 eindeutige KI-Texte vollständig | Netcup-Input 250 Texte erzeugt |
| 2.4b R2 Netcup / Merge | nicht gestartet; Entscheidung über Nutzen des 250er-Zweitpasses offen | nach LINK05, ggf. bewusst schlankere Stufe, dann Linking |
| 2.4c | externe Textquellen noch nicht verfügbar | Quellenbeschaffung/Passagen/Provenienz; eigener Strom |
| Rang 8 OBJ_KI_AUDIT01 | abgeschlossen | Ausnahmen gezielt nacharbeiten, keine pauschalen Wiederholungsläufe |
| Rang 9 OBJ_QA01 | Python A/B abgeschlossen, C fehlt | Befunde als Flags, nicht Korrekturen |
| Rang 9 OBJ_QA02–10 | drei LLM-Prüfdimensionen abgeschlossen | Modellfeld verkleinern, weitere Dimensionen planen |
| SAM3/VFM und weitere Roadmap-Punkte | kein neuer Befund seit voriger Übergabe | bestehende Pläne beibehalten |
| Produktive DB-/Suchindex-/Graph-Integration | nicht freigegeben | Provenienz, Status und Qualitätsgrenzen erhalten |

Bewusste Projektentscheidung: Automatisierte Algorithmen und lokale LLMs, keine menschliche Annotation und keine weitere große Gold-/Benchmark-Runde als Voraussetzung für den Pilot-Vollauf. Das heißt **nicht**, dass die Ausgaben unabhängig verifiziert oder bereits produktiv freigegeben sind.

## 2. 2.4a – FULL01 endgültig zusammengeführt

1.898 Objekte, 19 museale Felder, GLiNER2 (alle Labels, Feldmodus), SBB, kuratierte Straßen; selektive direkte Gemma-4-12B-Extraktion auf 250 gerouteten Feldern. Kein isolierter GL2-only-Judge oder unabhängiger BENCH100. SBB-Host-Import wurde repariert (fehlende transformers-Paketmetadaten); nicht exakt zu verankernde Token wurden als Feldfehler protokolliert, keine stille Normalisierung der Quelle.

| Erwähnungsstatus | Vor Gemma | Nach Gemma | Veränderung |
|---|---:|---:|---:|
| accepted | 46.229 | 46.811 | +582 |
| candidate | 23.437 | 24.484 | +1.047 |
| ambiguous | 5.190 | 4.858 | −332 |
| Summe | 74.856 | 76.153 | +1.297 |

Direkter Vergleich im FULL01-Archiv über (Objekt, Feld, Start, Ende, Typ): 14 neue akzeptierte, 1.254 neue Kandidaten und 29 neue ambige Spans; 472 Kandidaten und 314 ambige Spans wurden akzeptiert; 218 zuvor akzeptierte wurden zurückgestuft. Keine vorher vorhandenen Span-Typ-Schlüssel entfernt. Das belegt einen Einfluss des Zweitpasses, **keinen gemessenen Qualitätsgewinn**. Die Auswahl von 250 Feldern war ein Betriebsdeckel (4.147 eligible), keine optimierte Schwelle. Gemma: 245 ok, 5 truncated; Gesamtstatus COMPLETE_WITH_EXCLUSIONS mit 31 protokollierten Feldfehlern (SBB allein 10). accepted ist eine automatische Fusionsentscheidung, keine verifizierte Identität.

Quelle: privates FULL01-Ergebnisarchiv; SHA-256 2d3d3e2d89064812a09179a6c397e7f45375b5be8ad8aab8b2c7b6c134147fe0.

## 3. 2.4a – tatsächlicher Ablauf des Entity Linkings

| Lauf | Methode | Aggregierter Befund |
|---|---|---|
| LINK01 Hetzner | Bereinigung, Deduplikation, typgerechte lokale OpenSearch-Kandidatensuche | 76.153 Erwähnungen, 27.502 Oberflächengruppen; 17.840 Query-Gruppen, 18.606 Query/Index-Aufträge; 8.203 mit Treffern, 28.414 Kandidaten, 4.069 gekappte Listen, 10.403 ohne Treffer |
| LINK02 Netcup | Python-Regelranking mit Namen, Alias, Kontext, Datum und Straßenzeugen; kein LLM | 1.779 GND- und 268 Straßenregister-Vorschläge (Erwähnungen), 9.946 ungelöste akzeptierte Objektgruppen |
| LINK03 Hetzner/Netcup | 3.726 zielgerichtete exakte Nachsuchen, dann Reranking | 1.847 exakte Scopes vollständig, 1.879 ungelöst, 9.865 exakte Kandidaten; 4.513 GND- und 325 Straßenregister-Vorschläge; 7.935 ungelöste akzeptierte Objektgruppen |
| LINK04 Hetzner | Offline-Snapshot-Abgleich (DICT02) über 8,68 Mio. Normdatendokumente; normalisierte Namen/Aliasse, Personeninversion, Ziel-Hashmap | 17.840 Query/Index-Paare, 4.809 mit exakten Treffern, 582 zuvor trefferlose Paare jetzt exakt, 2.623 zusätzliche Query-Dokument-Paare (Summe), 73 gekappte Kandidatenlisten |
| LINK05 R2 Hetzner | Snapshot-Kandidaten nachladen, erneutes Regelranking, gezielte Dokumentabfrage für Judge-Queue | 1.342 fehlende Metadatendokumente nachgeladen, 0 nicht gefunden; 1.525 zusätzliche Query-Kandidaten-Paare integriert, 0 Snapshot-Konflikte, 4.736 komplette exakte Snapshot-Scopes; 100 Judge-Fälle ohne Katalogexklusion |
| LINK05 R2 Netcup | Lokaler kontextbezogener Qwen3.6-35B-A3B Judge | gestartet, noch kein Ergebnis |

**Aho-Corasick richtig einordnen:** DICT02 hat die Aho-Corasick-Automaten auf dem Vollkatalog für den vorherigen NER-/Gazetteer-Test tatsächlich eingesetzt. Für LINK01–03 liefen OpenSearch und Reranking; LINK04 scannt eingefrorene gzip-Kataloge mit einer Ziel-Hashmap, nicht einem erneuten Aho-Corasick-Freitextscan. Für bereits extrahierte Oberflächen ist exakter Lookup per Hashmap/Aliasindex zweckmäßig. Der künftige Exact-first-Pfad soll vollständige Namens-/Alias-Suche vor Fuzzy und semantischer Prüfung nutzen. Exakte Gleichheit dient der Kandidatenerzeugung, nicht als Identitätsbeweis.

### LINK05 R2: Ergebnis vor LLM-Judge

| Zustand | LINK03 | LINK05 R2 |
|---|---:|---:|
| GND-Vorschläge (Mentions) | 4.513 | 5.094 |
| Straßenregister-Vorschläge (Mentions) | 325 | 325 |
| unterschiedliche GND-IDs | 1.374 | 1.573 |
| unterschiedliche Straßenregister-IDs | 120 | 120 |
| Objekte mit mindestens einem Vorschlag | 1.395 | 1.439 |
| no_hits | 17.521 | 16.013 |
| deferred | 30.311 | 30.311 |
| concept_candidates_only | 3.121 | 3.558 |
| truncated_candidates | 6.665 | 6.835 |
| nonexact_candidates | 3.361 | 3.359 |
| ambiguous_candidates | 6.403 | 6.533 |
| ner_uncertain | 3.933 | 4.125 |

Von den 5.419 Vorschlägen sind 5.001 name-only und 418 regelbasiert kontextgestützt (LINK03: 4.430 / 408). 3.866 verschiedene Objekt/Oberflächengruppen mit Vorschlag; 1.439/1.898 Objekte (75,8 %) haben mindestens einen Vorschlag, **keine Aussage über die Korrektheit**. Alle 5.419 stammen aus automatisiert akzeptierten NER-Mentions. In LINK05 sind 7.870 Objektgruppen für die begrenzte Judge-Queue geeignet, nicht automatisch freigabefähig. Keine Propagation allein nach gleicher Zeichenkette. Sachbegriffe sind keine Identitätsnachweise eines individuellen Werks/Produkts/Ereignisses; ZEIT und ADRESSE separat behandeln. Snapshot-Completeness bedeutet nicht globale oder aktuelle Katalogvollständigkeit.

LINK05 R2: Nach dem vollständigen Reranking zeigte die gezielte Metadata-Abfrage eine fehlende Allowlist-Freigabe für den Straßenindex. Gezielt repariert, altes Programm und Manifest gesichert, Hash aktualisiert, erneuter Lauf mit wiederverwendeten Abfragen erfolgreich.

Private Artefakt-Hashes: LINK03 Netcup-Ergebnis fbc931afc590c622b3211b6c6060371208c41d2417fe611c705480b6ca38f4fb; LINK04 74c3508f65ac4bb913250e14d94831f85fdbee5c0d2b294e6a5b03a206ebdd35; LINK05 R2 Hetzner 0926c38f7466febfde1f4ff2d16bf44fa84702d6b851fefbed76d77fc73ca5b8. Runtime-Pakete und Einzelresultate außerhalb Git; keine Neuveröffentlichung privater Daten.

### Übernahme der Inventory-Reader-V2-Logik

Fachliche Vorarbeit aus Museum Inventory Reader V2 (LLM5/Flow 03 und BlockEntityValidator/Flow 05; Code-Review des September-Standes): typbezogene GND-Provider, Name/Alias, Lebensdaten, Rolle/Beruf, Orte, institutioneller Kontext, Straße/Bezirk/Postbezirk, legitimes no_match, Audit. Das ist eine eigene historische Inventarbuch-Pipeline, nicht das Keyword-GND-Modul dieses Repos. Die bestehende Knowledge-Provider-Architektur bleibt perspektivisch wiederverwendbar.

R2 adaptiert die fachlichen Regeln, aber **nicht** den vollständigen Agentloop: lokales Qwen, bereits gelieferte Kandidaten, keine OpenRouter-/externen Webaufrufe, keine neuen Modelle. Aktive persönlich ausgeübte Rolle zeitlich prüfen; spätere Abzüge, Darstellung, Nachlass etc. nicht allein wegen Lebensdaten verwerfen. Namenswechsel/abweichende volle Vornamen nicht still ersetzen. Fehlende Normdaten sind kein Widerspruch. GND-ID nur aus einem tatsächlichen konkreten Datensatz, nicht aus Modellwissen; Straßenregisterschlüssel bleibt separat. Ein erfolgreicher HTTP-Aufruf ohne tatsächlichen Treffer ist keine ID-Verifikation (Schwachstelle der älteren Validator-Implementierung).

Judge: maximal 100 nach Typ/Status ausgewählte Objektgruppen, nur akzeptierte NER, 1–8 Kandidaten aus nicht abgeschnittenem Scope; _mget prüft Identität und unveränderte Namen und reicht zusätzliche Berufs-/Tätigkeitsfelder weiter, soweit vorhanden. JSON-Schema, Kandidatenschlüssel, wörtlicher Namensbeleg und wörtliche Nicht-Namens-Kontextbelege auf beiden Seiten, Abstinenz bei Mehrdeutigkeit oder zu wenig Evidenz. needs_research und no_supported_candidate_in_pool strikt getrennt, letzteres kein globales no_match. Lokale 9/9 Tests, reale Snapshot-Integrität 17.840 Paare; laufender Netcup-Judge nicht als bestanden behaupten. Keine automatische Übernahme in die DB. Optionale vertiefende Recherche über historische Register/weitere Provider nur später und gezielt.

## 4. 2.4b – KI-Quellen und nächste Stufe

R2 ersetzt die zu breit gestartete R1. Sechs Quellen (Master Caption 1.898, Qwen-Rohcaption 1.898, Gemma-Rohcaption 1.898, Transkription 1.294, Schwerpunkt-Synthese 1.898, grüne/gelbe Schwerpunkt-Hauptbegründung 2.140). 11.026 Vorkommen, 10.769 unterschiedliche Texte. Beide Rohcaptions bleiben, weil Synthesen Entitäten glätten können. Keine erneute NER auf strukturierten/GND-orientierten Keywords, abgeleiteten Textprojektionen oder Machine Heart. Schwerpunkt-Nennungen nur Kontextkandidaten, KI-Quellen niemals als Museumsoriginal deklarieren. Mehrere KI-Captions desselben Gegenstands sind keine unabhängigen historischen Belege.

Hetzner R2 GL2/SBB-Baseline abgeschlossen, 41 GL2-Checkpoints aus R1 übernommen, SBB 10.769/10.769 ohne Fehler. Vollständige GL2-Fehlerzahl nicht aus letzter Logzeile ableitbar. 10.325 eligible, 250 geroutet. Netcup-Input erstellt (SHA-256 8ea77eacaa93dc6a3d07529eb868adfc06c85e8a88aa3e1967d8911d5a80a461). Die zweite Stufe ist selektive **direkte NER-Extraktion durch Gemma**, kein GND-Judge. Nutzen/Kosten im Licht des FULL01-Vergleichs entscheiden; keine bestätigte Ausführung. Erst nach LINK05 und nach Entscheidung über Zweitpass/Finalisierung zusammenführen und Linking anschließen. Bestehende, aus 2.4a stammende ID-Vorschläge können Retrieval stützen, nicht automatisch auf KI-Erwähnungen übertragen. Original, KI-Text und externe Passage getrennt speichern.

## 5. Rang 8/9 – Datenqualität: Python plus lokale LLMs

Drei kumulative Evidenzsets: A Museumsoriginal, B A plus KI-Daten, C B plus externe Textquellen (2.4c). Unterschiedliche Chancen für Befunde, keine direkte F1- oder Qualitätsrangfolge nach bloßer Anzahl. Zunächst Python-Screening, dann thematisch getrennte kleine LLM-Prompts statt eines monolithischen QA-Prompts.

**OBJ_QA01 Netcup:** A 330 Reviewflags (251 Rollenlistenlängen, 79 Ereignislistenlängen); B +686 Run-Count-Dissense, kumulativ 1.016; C NOT_AVAILABLE (0 externe Objekte). Keine Wahrheit gemessen, keine Korrektur. Vorangehendes Vollständigkeits-Audit siehe Quellen-Dokument.

**OBJ_QA02:** erstes lokales Qwen3.5-9B-Experiment an zehn Museumsobjekten im A-Arm (8 ok, 2 review_required; 5 WIDERSPRUCH/2 VERDACHT). Promptwechsel zu präziseren getrennten Prüfdimensionen. Danach QA03–08 temporal, QA09 geografisch, QA10 Person/Rolle, jeweils dieselben zehn Objekte, sechs lokale Modellarme. Drei Frontier-Chatmodelle als zusätzliche Vergleichsstimmen (keine unabhängige Wahrheit und kein Beweis über eingesetzte Tool-Calls). Lokale Inferenz llama.cpp/CPU, 12 Threads; bestehende GGUF-Quants, strukturierte Ausgabe, wörtlich geankerte Belege; technische Exklusionen getrennt. Muse lief mit low thinking, übrige Arme off. Kein neuer Download für Linking.

| Modellarm | Temporal s / 10 | Geo s / 10 | Person s / 10 | Mittel s/Objekt/Prüfung | Technisch ok / 30 | Explorative Vergleichsbefunde* |
|---|---:|---:|---:|---:|---:|---:|
| QA03 Qwen3.5 9B Q4_K_M | 133,7 | 131,7 | 180,7 | 14,9 | 30 | 0/8 |
| QA04 Gemma4 12B Q4_0 | 246,6 | 284,2 | 311,9 | 28,1 | 28 | 3/8 |
| QA05 Qwen3.6 35B A3B Q4_K_M | 200,6 | 192,2 | 277,6 | 22,4 | 29 | 6/8 |
| QA06 Qwen4 35B A3B Q4_K_M | 406,4 | 322,3 | 341,3 | 35,7 | 30 | 7/8 |
| QA07 Gemma4 26B A4B Q4_0 | 226,2 | 167,7 | 203,0 | 19,9 | 29 | 4/8 |
| QA08 Muse Glimmer 1.5 30B Q4_K_M | 1.582,9 | 1.153,2 | 1.535,7 | 142,4 | 30 | 7/8 |

*Nachträglich ausgewählte acht fachliche Vergleichsbefunde aus Frontier-Vergleichen (4 temporal inkl. einer Unklarheit, 1 geografisch, 3 personenbezogen); mehrere Dimensionen können denselben Objektsachverhalt enthalten. Treffererkennung, nicht F1; keine unabhängige oder menschliche Referenz, kein vollständiger FP-Score. Laufzeiten sind Gesamtinferenzzeit pro 10 Objekte, kein token-normalisierter Durchsatz. QA03 hat im früheren QA02-Prompt Befunde geliefert; 0/8 gilt nur dieser Referenzauswahl, nicht allgemein.

- Temporal: Muse findet alle vier fokussierten Auffälligkeiten, insbesondere spätere Patentgravur gegenüber früherer Herstellungsdatierung; Qwen3.6 übersieht diesen Befund. Ein historischer Bezug ist nicht automatisch eine Herstellungsdatierung.
- Geo: Qwen3.6/Qwen4 erkennen Ortsnamensschreibfehler, andere Modelle nicht. Außerhalb des Prüfauftrags wiederholte Datierungskonflikte zählen nicht als geografische Stärke.
- Person: Muse und Qwen4 treffen drei Vergleichsfälle (unmögliche Lebensdaten, unvollständiges Personenfeld mit abweichender Rollenzuordnung, abweichender Vorname); Muse liefert dabei genau drei Befunde. Qwen3.6 zwei, produziert zusätzliche Hypothesen und vermisst den Vornamenskonflikt. Listenlängenabweichung darf nicht als sichere Paarung ausgelegt werden.
- Qwen3.6-MoE ist schneller als Gemma12B-Dense in diesen Tests; Architektur kann den Vorteil erklären, nicht aus diesen Runs isoliert nachgewiesen. Gemma26B ist schneller, jedoch mehr semantische Fehlalarme/ausgelassene fokussierte Befunde.

**Derzeitige empirisch begründete Arbeitswahl (nicht allgemeines Modellranking):** Qwen3.6-35B-A3B als Standard für lokale Identity-Judges und Routinetests; Qwen4 als leistungsfähiger, etwas langsamerer Vergleich; Gemma26B als alternative Modellfamilie in Reserve. Gemma12B und Qwen3.5-9B für weitere gleichartige QA-Runden pausieren (bestehende NER-Zweitpässe nicht automatisch ändern). Muse für schwierigere Quellenkritik, Widerspruchsanalyse, Provenienz und Synthese separat vorsehen, nicht wegen einfacher Prompts verwerfen. Keine flächendeckenden QA-LLM-Aufrufe nur wegen dieser 10er-Befunde. Qualität: richtige Befunde, begründete Unsicherheit, keine unnötigen Korrekturbehauptungen, sauberer Quellenbeleg.

## 6. Anschlussplan und Betrieb

1. Netcup LINK05 R2 laufenden Judge (100 Fälle) beenden lassen; Resultate nach Status (gestützter Vorschlag, offene Recherche, nicht gestützt im Pool, technischer Fehler) und Typ auswerten. Kein erneuter Kandidaten-Vollscan. Umfang der nächsten lokalen Judge-Welle anhand tatsächlicher Ergebnisse bestimmen, nicht blind alle 7.870 Gruppen eskalieren. Name-only nicht als verifiziert ausgeben.
2. Hetzner hat 2.4b Baseline fertig. Entscheidung über bereits vorbereiteten 250er Gemma-Zweitpass nach dem FULL01-Mehrwert (nur Span-/Statusänderung belegt). Netcup nicht parallel mit einem anderen LLM-Lauf belegen; Locks der verschiedenen Runner ersetzen keine gemeinsame Ressourcenplanung.
3. 2.4b nach Finalisierung deduplizieren, exakte GND-/Register-Suche mit den vorhandenen Katalogen/IDs vor Fuzzy; Kandidatensuche und Kontextentscheidung getrennt. GND-Keyword-Bestand nicht nochmals über freie NER laufen lassen.
4. QA: erst nächste Dimension/Prompt gemeinsam festlegen; kleinere Modellmatrix für Routine. A/B/C getrennt halten, keine externe Textquelle vortäuschen. Verifizierte Normdaten könnten später temporal/geografische QA objektiv stützen; nicht aus Modellwissen oder unsicheren Links Folgefehler erzeugen.
5. Infrastruktur: Hetzner-Systempartition zuletzt 91 % gefüllt, Swap nahezu voll belegt; vor größeren weiteren Läufen Platz/Prozesse prüfen, keine laufenden Caches oder Artefakte blind löschen. Netcup für CPU-Inferenz, Hetzner für lokales OpenSearch/GND/Orchestration. Keine produktive Datenänderung. Laufzeiten auf TOP10 sind keine verlässliche Hochrechnung für 300.000 Objekte.
6. 2.4c, Graph/RAG, SAM3-Integration und sonstige Roadmap getrennt nach offener Datenverfügbarkeit und Abhängigkeiten planen; die 78 Punkte aus Rang 14 unverändert.

Private Laufpakete: FULL01, ENT_04B_R2, ENT_04A_LINK01–05 einschließlich R2, OBJ_QA01–10. Die ungeprüften Host-Adapter und Rohdaten werden nicht als neue öffentliche Core-Funktion oder Modellfreigabe ausgegeben. Aktualisierung betrifft den Post01-Arbeitsbranch, nicht main.
