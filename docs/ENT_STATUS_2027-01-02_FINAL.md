# ENT und Objekt-QA – Pilotabschluss und Arbeitsübergabe (02.01.2027)

**Verbindlicher Arbeitsstand auf dem Post01-Branch, nach LINK_FINAL01 und Start QA11–16.** Dies ist die Fortsetzung der [Vorarbeiten seit 30.12.](ENT_STATUS_2027-01-01.md), der [Quellen-/Vollständigkeitsanalyse](ENT_04B_QUELLEN_AUDIT_2027-01-01.md) und des [Zwischenstands vom 02.01. vor LINK06](ENT_STATUS_2027-01-02.md). Die älteren Berichte bleiben historische Mess- und Entscheidungsprotokolle. Diese Übergabe ersetzt ihre offenen Anschlussaufträge, nicht ihre historischen Befunde.

Grundlage: übermittelte Betreiberlogs, lokal gelesene private Ergebnisarchive, maschinell wiederholte Hash- und Bestandsprüfung des finalen Archivs. Kein Live-Zugriff auf Server oder Datenbanken in dieser Abschlussauswertung. [Maschinenlesbarer aggregierter Befund und Artefakt-SHAs](ENT_PILOT_AGGREGATES_2027-01-02.json). Kein Rohtext, keine Inventarnummer, keine privaten Themeninhalte, keine individuellen Normdaten-IDs, keine Zugangsdaten im öffentlichen Repo. Runtime-Pakete und operative Eingaben bleiben privat; keine Erweiterung des produktiven Core behauptet.

## 1. Neue verbindliche Entscheidungen

| Arbeitsblock | Stand | Anschluss |
|---|---|---|
| 2.1 / 2.3 vorhandene Akteure und Orte | Originalexport mit IDs und Rollen noch offen | bestehende Identitäten bevorzugen; kein Ersatz durch NER |
| 2.2 strukturierte Datierungen | Python-Pilot abgeschlossen | deterministische Normalisierung getrennt; keine automatische Verengung |
| 2.4a FULL01 | Pilot technisch abgeschlossen mit Ausschlüssen | keine erneute NER |
| 2.4b R2 Qwen | Pilot technisch abgeschlossen mit Ausschlüssen | keine erneute NER |
| Entity Linking 2.4a/b, LINK01–09, LINK_FINAL01 | konsolidierter Pilot abgeschlossen, keine unabhängige Verifikation | **einfrieren**, keine LINK10+-Experimente auf Verdacht |
| 2.4c zusätzliche Textquellen | ausdrücklich **pausiert** (Entscheid 02.01.) | keine Beschaffung, kein Lauf, keine RAG-Arbeit bis neuer Auftrag |
| Rang 8 Datenvollständigkeit | OBJ_KI_AUDIT01 abgeschlossen | gezielte Nacharbeit später; keine pauschalen Wiederholungsläufe |
| Rang 9 Plausibilität | Python A/B plus LLM-Zeit, Geografie, Person/Rolle abgeschlossen; QA11–16 auf Netcup gestartet | Ergebnisse auswerten, nicht vorwegnehmen; B/C-LLM-Prüfung gesondert |
| SAM3/VFM, Rang 3–7 und 10–14 | kein neuer Befund in diesem Arbeitsstrang | bestehende Roadmap inkl. 78 Use Cases unverändert |
| Produktive DB-/Suchindex-/Graph-Integration | nicht freigegeben | unverified bleibt unverified; keine automatische Facetten-/Identitätsfreigabe |

Projektentscheidung seit 31.12.: keine menschliche Annotation und keine weitere große Gold-/Benchmark-Runde als Voraussetzung für den Pilot-Vollauf. SILVER100: 100 Objekte (20 DEV, 80 TEST), 1.783 akzeptierte/19 ambige Fundstellen. Das ist KI-Silver; BENCH100 wurde nicht durchgeführt. Qualitätsrangfolgen, absolute Precision, Recall und F1 der Produktionspipeline sind nicht bestimmt. TOP10-Proxy, korrelierte Triple-LLM-Auslassungen und kontaminierter CASC01-Offline-Filtervergleich bleiben methodische Grenzen. Keine neue OpenRouter-Inferenz seit dem Silver-Pfad. Keine neue Modellrunde, keine externe Recherche und keine Datenbankänderung im Linking-Abschluss.

## 2. Extraktion: 2.4a und 2.4b

| Einheit | FULL01 2.4a | R2 Qwen 2.4b |
|---|---:|---:|
| Objekte | 1.898 | 1.898 |
| Quellen | 19 Museumsfelder | sechs KI-Quelltypen |
| Eindeutige KI-Texte | – | 10.769 |
| accepted | 46.811 | 65.188 |
| candidate | 24.484 | 52.003 |
| ambiguous | 4.858 | 7.207 |
| Summe Erwähnungen bzw. KI-Textspans | 76.153 | 124.398 |
| Geroutete LLM-Eingaben | 250 | 250 |
| LLM ok / truncated | 245 / 5 | 242 / 8 |
| Status | COMPLETE_WITH_EXCLUSIONS | COMPLETE_WITH_EXCLUSIONS |

Verschiedene Zähleinheiten! Die 124.398 sind Entscheidungen im KI-Textstrom; nach Rückprojektion deduplizierter Texte auf ihre Referenzen enthält LINK_FINAL01 124.654 KI-Erwähnungsreferenzen. Nicht als neue Entitäten oder zusätzliche richtige Fundstellen interpretieren.

### 2.4a: Feldmodus, konservative Fusion
GLiNER2 alle Labels, SBB-Kernsignal, Berliner Straßenregister, direkte Gemma4-12B-Feldextraktion für maximal 250 der 4.147 eligible Felder. 31 protokollierte Feldfehler (davon 10 SBB); fehlerhafte Tokenverankerung nicht still repariert. Gegenüber vor Gemma 74.856 Mentions: +1.297; accepted netto +582; 218 zuvor akzeptierte zurückgestuft. Kein gemessener Qualitätsgewinn. 166 gekürzte Beschreibungen (8,75 %) bereits im Quellbestand; Ursache nicht geklärt. Person, Ort, Organisation/Unternehmen, Bauwerk, Straße/Platz, Adresse, Zeit, Ereignis, Veranstaltung, Werk, Produkt, Marke: feine 13 Klassen. Zeitnormalisierung, Adressauflösung und Sachbegriffszuordnung separat.

### 2.4b: bewusst ausgewählte Textquellen und MoE-Wechsel
R1 zu breit (18.458 verschiedene Texte), R2 bewusst begrenzt auf Master Caption, beide Rohcaptions (je 1.898), Transkriptionen (1.294), Schwerpunkt-Synthese (1.898) und grüne/gelbe Schwerpunkt-Hauptbegründungen (2.140). 11.026 Vorkommen, 10.769 eindeutige Texte. Beide Rohcaptions bleiben, weil Synthesen Namen glätten können. Keine freie NER auf strukturierten/GND-orientierten Keywords, abgeleiteten Textprojektionen oder Machine Heart. Schwerpunkt-Nennungen nur Kontext. Keine Änderung an diesen Quellmodulen.
GLiNER2/SBB auf Hetzner, 41 vorhandene GL2-Checkpoints übernommen; SBB 10.769/10.769 ohne Fehler, alle GL2-Fehler nicht aus letzter Logzeile ableitbar. 10.325 eligible, 250 geroutet. Gemma12B-Zweitpass begonnen, aus Durchsatzgründen durch Qwen3.6-35B-A3B ersetzt; vollständiger Qwen-Lauf auf dem gleichen 250er-Auftrag, kein gemischter Gemma/Qwen-Ergebnisstand. Lokale llama.cpp-Inferenz (12 Threads, ctx 12288, thinking off), 242 ok, 8 truncated. Merge erfolgreich. Kein kontrollierter Modellvergleich des NER-Zweitpasses und keine Schlussfolgerung über Genauigkeitsgleichheit. 2.4a nicht nachträglich erneut rechnen.

GLiNER2-Revision ce747d79a8e362d3dee0b0b26d1201f7f1a8615a, gliner2 2.1.0, torch 2.8.0+cpu, transformers 4.57.6, Floor 0,3 (Kandidaten, keine kalibrierte Wahrscheinlichkeit). SBB native Revision 275b15bb082a443701a3752311849988d8880034; Core LOC/ORG/PER, originaler Decoder, torch 2.6.0+cpu. Transformers-Metadaten bei SBB nicht verfügbar, Hostadapter repariert; keine Behauptung vollständiger portabler Neuinstallation. Die finalen R2-Qwen-Manifeste pinnen Schema, Code, Runner, Gewichte und Image. Sie liegen im privaten Archiv.

**Oberflächenvergleich R2** (Vergleichsrelationen, nicht eindeutige Personen oder Beweise):

| Quelle | neu gegenüber Original/GND | Originaloberfläche | GND-Oberfläche | Caption-Oberfläche (nur Kontext) |
|---|---:|---:|---:|---:|
| Master Caption | 9.737 | 1.387 | 923 | – |
| Qwen-Rohcaption | 7.665 | 1.189 | 936 | – |
| Gemma-Rohcaption | 5.752 | 1.233 | 686 | – |
| Transkription | 4.487 | 1.118 | 70 | – |
| Schwerpunkt-Synthese (nur Kontext) | 5.462 | 3.915 | 605 | 340 |
| Schwerpunkt-Begründung (nur Kontext) | 4.296 | 2.300 | 512 | 204 |

Neue KI-Oberfläche ≠ neue historische Information. Doppelte Modellnennung ≠ unabhängige Evidenz. Akzeptiertes NER-Span ≠ Identität.

## 3. Linking: gesamter Verlauf und tatsächliche Architektur

Frühe Schritte detailliert im [Zwischenbericht](ENT_STATUS_2027-01-02.md). Hier ergänzt bis zum Abschluss. Die Vorschlagszahlen bis LINK08 sind Erwähnungen, keine deduplizierten Objekt-ID-Paare und keine Genauigkeit.

| Stufe | Tatsächliche Methode | Ergebnis |
|---|---|---|
| LINK01 Hetzner | Bereinigung, typisierte Deduplikation, OpenSearch-Kandidatensuche | 18.606 Aufträge, 8.203 mit Kandidaten, 28.414 Kandidaten, 4.069 gekappte Pools, 10.403 ohne Treffer |
| LINK02 Netcup | Python-Regelranking | 1.779 GND + 268 Straßenregister |
| LINK03 beide Hosts | 3.726 exakte Nachsuchen, Reranking | 4.513 GND + 325 Straßenregister |
| LINK04 Hetzner | 8,68 Mio. Normdatendokumente aus DICT02 offline gegen Ziel-Hashmap | 582 frühere Nullabfragen jetzt exakt; 2.623 zusätzliche Query-Dokument-Paare |
| LINK05 R2 Hetzner | ergänzende Kandidaten und ID-Metadaten, Reranking | 5.094 GND + 325 Straßenregister; 5.001 name-only, 418 kontextbezogen |
| LINK05 R2 Netcup | 100 schwierige Fälle, Qwen3.6, Kandidaten-/Zitatprüfung | 13 LLM-Kontextvorschläge, 40 ohne gestützten Kandidat im Pool, 25 Recherche offen, 22 Fehler; 3.563,4 s; 8 gleiche Vorschläge wie Regel |
| LINK06 Hetzner | Kontext-/Alias-/Zeitregeln, Evidenz, keine neue Suche | 3.672 GND + 330 Straßenregister; 1.863 Zustandsänderungen, 14.993 offene Recherchegruppen, 14,6 s |
| LINK07 Hetzner | Feldtriage, geografische Anker, gezielte Varianten-Lookups | 3.523 GND + 330 Straßenregister; 600 von 645 geplanten Queries, 168 mit Exact, 461 neue unterschiedliche Kandidaten-IDs in 214 Gruppen, keine neue Identitätsauswahl |
| STATUS01 Hetzner | Infrastruktur-Inventur, read-only | sechs Indizes ok, 39/39 keyword + 39/39 hybrid ausgeführt, 24/24 Snapshot-Dokumente wiedergefunden; 39 bzw. 33 vollständige Ergebnis-Scopes |
| LINK08 Hetzner | Exact-first msearch, namentliche historische Straßenaliasse, PostgreSQL-Keyword-Kontext, gedeckeltes Fuzzy | 7.648 Exact + 600 von 6.038 Fuzzy erfolgreich; 1.251 Mention-Matches zu bestehenden grünen PG-Keywords; nur drei neue kontextbezogene Vorschläge; 3.525 GND + 331 Straßenregister |
| LINK09 Netcup | 100 schwierige Gruppen, referenzbasierter lokaler Judge | 19 Kontextvorschläge, 44 not_named_entity, 18 ohne gestützten Kandidat, 5 Recherche, 13 invalid_output, 1 truncated; 2.837 s; 4 Vorschläge in gekappten Pools |
| 2.4b LINK01 Hetzner | Exact-first für KI-Oberflächen mit separatem Scope | 66.265 Objekt/Typ/Oberflächengruppen; 16.825 Exact, 600 von 5.040 Fuzzy; keine Identitätsauswahl |
| LINK_FINAL01 Hetzner | Offline-Konsolidierung ohne neue Suche oder Modelle | 112.757 Gruppen, 3.611 unterschiedliche Objekt/Namespace/ID-Vorschläge, davon 81 kontextgestützt |

LINK05 und LINK09 sind gezielt schwierige Diagnosequeues, keine Zufallsstichproben. Weder Vorschlagsquote noch Abstention noch Fehlerreduktion darf als gemessene semantische Korrektheit gelesen werden. LINK09 verkürzt den Ausgabevertrag (Referenzen statt wörtlicher LLM-Zitatabschrift); verbleibende Outputfehler und semantische Namens-/Teilspanfehler zeigen die Grenze. Keine automatische Übernahme seiner 19 Vorschläge. Der Status not_named_entity bleibt Review-Signal, kein tatsächliches Entfernen des NER-Spans.

LINK06 entzieht u.a. 1.361 name-only Aliasvorschläge ohne Kontext, 13 bei Kontextkonflikt, 18 wegen historischer Periode; 98 explizit kontextgestützt + 5 neu explizit, 320 schwach kontextgestützt. LINK07 stellt 4.958 Nicht-Identitätsfeld-Mentions zurück (Personenfunktionen 3.071, Material 717, Technik 940, Personenereignisse 196, Datierungsereignisse 34). 149 alte reine Namensvorschläge werden entzogen. 2.346 geografische Anker-Mentions in 1.333 Gruppen. Ein Ort als Objektbezug ist keine Identitätsauswahl einer anderen Entität. 12.712 ungelöste Gruppen ohne Anker. Diese Regeln sind Hygiene, nicht Nachweis von 4.958 falschen NER-Spans.

### Architekturreview und Konsequenzen
Drei Modellreviews nach LINK07 (Gemini, ChatGPT, Claude; gemeinsame Unterlage, keine unabhängige Wahrheit) konvergieren: exakte Beschaffung vor Ranking, Feld-/Typ-Triage vor LLM, keine globalen Eindeutigkeitsbehauptungen, unkappte Pools bzw. explizite Unvollständigkeit, Kontext unterscheidender Gegenkandidaten, vorhandene Normdaten bevorzugt, kompakte Referenz-IDs statt generativer Zitate. Vorschlag eines persistenten Namensindexes SQLite/LMDB wurde **nicht umgesetzt**, nachdem vorhandene OpenSearch- und PostgreSQL-Infrastruktur geprüft wurde. Kein neues paralleles Normdaten-Backend bauen ohne gemessenen Engpass.

- Aho-Corasick (DICT02, POST01 vorbereiteter separater Pfad) ist ein Werkzeug für das Finden unbekannter Textstellen gegen Wörterbücher. Vollkatalog-DICT02 war technisch möglich, aber ungefilterte Proxy-Precision 7,35 %. LINK04 ist ein Hashmap-Snapshot-Abgleich bereits extrahierter Oberflächen, kein Aho-Corasick-Lauf. POST01s eigener Vollscan wurde nicht als ausgeführt belegt.
- Für bekannte Spans: typisierte exakte Lookup-Schlüssel, deduplizierte Batch-Abfragen, kontrollierte Alias-/Inversionsvarianten, vorhandene GND-/Register-IDs; Fuzzy nur nach Hygiene und begrenzt; OpenSearch bleibt vorhandener Rechercheprovider. Semantisches Retrieval bzw. Ranking ist kein Identitätsbeleg. Keine neue Suchbaum-Infrastruktur.
- STATUS01: lokales OpenSearch mit gnd_personen, gnd_organisationen, gnd_orte, gnd_sachbegriffe, berliner_strassen, berlin_geodaten. Read-only PG-Abdeckung geprüft. Keyword/Hybrid kleine Messung 40,2/92,7 ms (laut Statusbericht), kein Produktions-Durchsatzbenchmark; Snapshot und Live-Revision können differieren.
- Inventory Reader V2 (LLM5/Flow03) liefert fachliche Muster: Name, Lebens-/Existenzdaten, reale Rolle/Ereignis, Orte, historische Straßen und Gegenbelege, legitimes no_match, Audit. Kein Port des 6-Runden-Toolagenten, kein Web-Aufruf in diesem Pilot. Name-only, Synonymgleichheit, Verweis auf eine Zeitperiode oder Popularität reichen nicht. Expliziter lokaler Konflikt verhindert positive Vorschläge.
- LINK08 verarbeitet historische Straßennamen als nested Keyword-Feld. PG-Keyword-Snapshot korrelierte KI-Evidenz, nicht unabhängige Ground Truth. Der erste LINK08-Versuch endete ohne Abschluss bei 4.656/7.648; Prozess nicht mehr vorhanden. Wiederanlauf nutzte Checkpoints und endete erfolgreich. Die gemeldeten 45,9 s beziehen sich auf den Abschlussversuch, nicht auf den gesamten vorherigen Ressourcenverbrauch. Keine Ausfallursache sicher nachgewiesen; belegter Swap ≠ aktive Swap-Last.

### 2.4b Kandidatensuche
124.654 Referenzen: 86.584 positive Caption-/Transkriptionsnennungen, 30.626 Topic-Kontext, 5.896 Caption-Audit, 1.548 zurückgewiesene Rohzitate. Von 66.265 Objektgruppen: 14.519 Caption-Kandidaten, 11.405 rein kontextbezogene und 40.341 deferred. 827 Gruppen mit früherem 2.4a-Vorschlag, 3.066 mit GND-Oberflächenbezug aus Bestand; das ist keine ID-Übernahme. Triage: 3.453 generic_review, 261 generic_exact_review, 541 Meta-Labels, 753 zu kurz/nicht Name, 1.088 Adresse, 4.394 Zeit, 55.775 not_generic.
16.825 typisierte Query/Index-Aufträge, 3.723 mit Kandidaten, 10.884 Kandidaten, 132 unvollständige Scopes, 13.702 ohne Treffer im ausgeführten Suchraum. Nur 600 von 5.040 Fuzzy-Fällen bearbeitet. Nicht ausgeführte Suchpfade und unvollständige Listen bleiben offen. Audit-/Topic-/KI-Nennungen nie als Museumsoriginal oder als bestätigte neue Objektfakten behandeln.

## 4. LINK_FINAL01 – finaler Arbeitsbestand, nicht produktives Entity Linking

Schema: (Objekt-ID, NER-Typ, NFC/casefold/Whitespace-normalisierte Oberfläche) ist der Gruppenschlüssel; keine objektübergreifende Identitätsverschmelzung. Rohspans, Original-/KI-Dokument, Feld, Offset, Kanal, Quellenreferenz, Vorschlags-/Reviewstatus, ursprüngliche Candidate-Checks und Katalogpools bleiben getrennt. Starker Kontextvorschlag aus früherer Regelstufe bleibt vorläufig; Namensgleichheit in Original und KI reicht nicht zur Bestätigung. Neue KI-Kontextprüfung nur gegen tatsächlich geankerte KI-Texte und exakte Katalogkandidaten. Keine allein aus Objektjahr abgeleiteten Tätigkeitsrollen. Widerspruch und LINK09-Review bleiben offen; keine LLM-ID-Propagation. Topic erzeugt nur Kontextkandidaten, Sachbegriffe und Zeit/Adresse sind keine individuellen Identitäten.

| Kennzahl | Wert |
|---|---:|
| Objekte | 1.898 |
| Original-Erwähnungen | 76.153 |
| KI-Erwähnungsreferenzen | 124.654 |
| Summe Referenzen | 200.807 |
| Originalgruppen | 56.009 |
| KI-Gruppen | 66.265 |
| Überschneidung Original + beliebige KI | 9.517 |
| davon Original + Caption-Kanal | 2.944 |
| Union-Gruppen | 112.757 |
| bestehende GND-Schlagwortzeilen | 40.864 |
| deduplizierte Objekt/Normdaten-Namespace/ID-Vorschlagspaare | 3.611 |
| davon kontextgestützt | 81 |
| Gruppen mit Vorschlägen in beiden Kanälen | 201 |

Die 3.611 sind aus dem vollständigen Gruppenledger gezählt (einschl. Straßenregister, nicht nur GND); nicht zwingend neu gegenüber vorhandenen IDs. Die 81 sind deduplizierte kontextgestützte Paare; 81 Originalgruppen und 2 KI-Gruppen ergeben **nicht** 83 unterschiedliche Paare. 40.864 bestehende Zeilen sind ein separater eingefrorener Bestand, nicht Teil der neuen Vorschlagszählung. Keine unabhängige Verifikation, keine Trefferquote über die Gesamtmenge aller Gruppen (heterogene Typen, Kanäle, Status und Suchchancen).

| Status (Gruppen; nur vorhandene Kanäle) | Original | KI-Caption | KI-Kontext |
|---|---:|---:|---:|
| name_candidate_only | 2.597 | 1.151 | – |
| context_supported_proposal | 81 | – | – |
| cross_source_context_proposal | – | 2 | – |
| concept_candidates_only | 2.772 | 1.874 | – |
| geographic_anchor_only | 1.333 | – | – |
| review_ner_judge | 44 | – | – |
| review_conflict / review_cross_source_conflict | 10 | 4 | – |
| unresolved | 49.172 | – | – |
| unresolved_no_hits | – | 9.058 | – |
| unresolved_candidates | – | 2.427 | – |
| unresolved_incomplete_scope | – | 3 | – |
| deferred | – | 24.945 | 12.571 |
| context_candidates_only | – | – | 12.423 |
| not_present (Kanal fehlt) | 56.748 | 73.293 | 87.763 |

Kontextgruppe mit mehreren Kanälen kann in LINK01 anders als in FINAL01 gezählt werden (rein kontextbezogene Gesamtgruppe vs. Kontextkanal). Status ohne Treffer ist kein globales no_match. Großteil unresolved umfasst auch absichtlich zurückgestellte Klassen, nicht einen gemessenen Fehlerrate.

### Reproduzierbarkeit und Export
ENT_LINK_FINAL01_AIO (private Laufdatei) SHA-256 3bd2b5fae58ac7ab56615407e016e972fa34f428626c8e0e7b1bb5096637fc57. 14/14 Unit-Tests lokal und auf Hetzner, kompletter lokaler Replay vor Einbindung der serverseitigen LINK01- und PG-Snapshots; Serverlauf anschließend mit beiden Quellen abgeschlossen. Kein OpenRouter, keine OpenSearch-Abfrage im Abschluss, kein LLM, kein DB-Import. Status PILOT_PROPOSALS_NOT_VERIFIED. Ergebnisarchiv ENT_LINK_FINAL01_Ergebnisse.zip SHA-256 540c0e5c281c5a2dda2f6be533a0d14531e762043c70fcb1216af3a4b14b68e4. Lokal exakt gegen Betreiberhash geprüft; alle sieben gehashten Archivmitglieder verifiziert. Gruppen-Ledger SHA 788ead5e83705f0f8c2bb296ad2922001cb25842b108551157e2360364fe58a1 stimmt mit lokaler Vorprüfung überein. Finale Code- und Quellhashes im MANIFEST.json; lokal offline_test false bestätigt. 
Export enthält:
- MANIFEST.json und SUMMARY.json (Reproduzierbarkeit und aggregierte Ergebnisse)
- groups.jsonl (alle vier Quellenkanäle und frühere Entscheidungen)
- original_objects.jsonl, original_lookups.jsonl (eingefrorene LINK01-Quellen)
- ki_documents.jsonl, ki_lookups.jsonl (KI-Texte und Katalogpool)
- existing_gnd_keywords.jsonl (40.864 bestehende grüne Zeilen; eingefrorener PG-Stand).
Die Archive sind private Arbeitsartefakte. Öffentliche Dokumentation veröffentlicht nur aggregierte Befunde, Quell- und Codehashes; keine produktive Core-Integration. Kein stiller Datenverlust, aber keine Behauptung vollständiger NER oder korrekter IDs.

## 5. Rang 8/9 – aktueller QA-Stand

Vollständigkeits-Audit siehe [Quellen-Audit](ENT_04B_QUELLEN_AUDIT_2027-01-01.md): 186 fehlende Farbnamen (numerische Farbmerkmale vorhanden), 186 andere Objekte ohne Keyword-Modellmetadaten, 2 Machine-Heart-Läufe ohne Lesart/Nichtlesart-Begründung, weitere kleine Konsistenzfragen. Keine Reparatur erfolgt. 1.898 Laufnachweise für Captions/Schwerpunkte/Machine Heart, variable optionale Feldabdeckung; leere Felder ≠ fehlender Run.
QA01 Python: 330 Reviewflags A (79 Personen-Ereignislistenlänge, 251 Personen-Rollenlistenlänge), B +686 Run-Count-Dissense, 1.016 kumulativ; C nicht verfügbar. Drei Tiefen A=Original, B=A+KI, C=B+externe Quellen. 2.4c pausiert; C entsprechend nicht ausgeführt. 330/686 sind unterschiedliche Prüfgelegenheiten, keine Qualitätsmessung.
QA02–10: bisherige Vergleichsbefunde und vollständige Modellzeiten im [Zwischenbericht](ENT_STATUS_2027-01-02.md#5-rang-89--datenqualität-python-plus-lokale-llms); zehn gleiche dichte Objekte und drei Dimensionen. Qwen3.6-A3B als effiziente Arbeitswahl, Qwen4-A3B qualitativer Vergleich, Gemma26B-A4B Reserve, Muse Glimmer gezielt bei komplexeren Fällen. Explorative acht Befunde: QA03 0/8, QA04 3/8, QA05 6/8, QA06 7/8, QA07 4/8, QA08 7/8; kein F1, kein Modellranking allgemein. Muse 142,4 s/Objekt/Prüfung vs. Qwen3.6 22,4 s und Qwen4 35,7 s; abhängig von Aufgaben und Prompt, kein token-normalisierter Vergleich. Gemma12B 28,1 s. Frontier-Modellvergleich ohne garantierte identische Tools/Inferenzausstattung; keine externe Wahrheit.

**QA11–16 läuft auf Netcup (Betreibermeldung).** 140 lokale Aufrufe geplant, keine realen QA11–16-Ergebnisse übermittelt. Sechs weitere getrennte Dimensionen (Material/Technik, Maße/Mengen, Objektart/Funktion/Motiv, Provenienz/Erwerbung, Ereignis/Institution, Inschrift/Identifikator). Dieselben zehn TOP10-Objekte, Originalmetadaten A, 19 Felder, unveränderter Quellhash. Qwen3.6-35B-A3B (QA05) und Qwen4-35B-A3B (QA06) für alle sechs, Muse Glimmer (QA08) nur QA14/15. Gemma26B (QA07) optional, QA03/04 entfallen bewusst. 12 lokale Tests bestanden inklusive Mock-Lauf ohne reale Inferenz; drei Schema-Smokes vorgesehen, kein Hostabschluss behauptet. Keine neue Modellinstallation; llama.cpp gemeinsamer Inferenzlock, pro Objekt Checkpoint. Blindvergleichsdokumente enthalten denselben Systemprompt und zehn Eingaben; separate neue Chats, ohne Web/Tools, keine Vorbefunde. Externe Chats erhalten zusammen zehn Objekte, lokale je Einzelrequest: keine vollständige Gleichheit der Inferenzbedingungen. [Methodenvertrag und generische Systemprompts QA11–16](OBJ_QA11_16_METHOD_2027-01-02.md). Private Blindvergleichsdateien mit realen Objekten bleiben außen.

### Nächste Schritte und Scope Freeze
1. Netcup QA11–16 abschließen lassen, vorhandene Blindvergleichsdateien verwenden und fachlich konkrete Befunde, Abstinenzen, Schema-/Belegfehler und Laufzeiten vergleichen.
2. Keine weiteren Entity-Linking- oder NER-Optimierungsläufe auf Verdacht; keine QA-LLM-Vollausführung auf 1.898/300.000 Objekten aus TOP10-Ranking ableiten. Pilotarchiv für spätere kontrollierte Nutzung erhalten.
3. 2.4c **ruht**. Keine zusätzlichen Texte beschaffen; C bleibt NOT_AVAILABLE. Kein Start von Graph/Relation/Produktivimport ohne neuen fachlichen Auftrag. Bestehende Roadmap und andere Arbeitsstränge (insbesondere SAM3/VFM, Rang 14) nicht umdefinieren.
4. Betrieb: Hetzner OpenSearch/PostgreSQL/Orchestrierung, Netcup CPU-Inferenz. Kurzbefehl log auf beiden Hosts vorgesehen; bereits auf Hetzner aktiv beobachtet. Paketlogs, Fortschritt, Terminalstatus und Archive prüfen; Ctrl+C bei log beendet die Anzeige, nicht den Job (abhängig vom Helper). Startpakete nur nach Upload und erfolgreichem unzip, Fail-fast und eindeutige Runpfade; keine doppelten Inferenzläufe. Keine Secrets oder realen Netz-/Login-Daten im Repo. Hetzner Root zuletzt 91 % voll, Swap fast voll; vmstat zum betreffenden Zeitpunkt ohne aktive Swap-In/Out. Große Daten auf vorgesehenem Volume, keine Caches ohne konkreten Bedarf löschen.
5. Die Ergebnisse sind für konzeptionelle Arbeit, Suche als vorsichtiges Kandidatensignal und zukünftige Qualitätssicherung nutzbar, nicht als automatisch verifizierte Normdatenfacetten, Objektfakten oder Wissensgraph-Kanten freigegeben. Museumsoriginale, bestehende Normdaten, KI-Evidenz und abgeleitete Relationen separat; kein Import ohne ausdrückliche Entscheidung.

**Fazit:** technisch solide, vollständige Pilotbuchführung über 1.898 Objekte. Für die individuelle Normdaten-Identifikation bleiben die belastbar unterscheidenden Kontextbelege im Verhältnis zum Rechercheaufwand gering. Kein weiterer Großtest zur kosmetischen Steigerung von Vorschlagszahlen. Jetzt Fokus auf die laufende Plausibilitätsarbeit. Main bleibt unverändert.
