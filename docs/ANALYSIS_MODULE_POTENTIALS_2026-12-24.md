# Potenziale zusätzlicher Bild- und Textanalysemodule
Stand: 28.12.2026 · Ursprüngliche Recherche vom 24.12.; neue fachliche Priorisierung, kein Implementierungsauftrag

**Fortschreibung 01.01.2027:** Für Rang 2 (insbesondere 2.4a/b) und Rang 8 gelten die neueren tatsächlichen Befunde: [ENT-Gesamtstand](ENT_STATUS_2027-01-01.md), [Objekt-Dimensionen und KI-Audit](ENT_04B_QUELLEN_AUDIT_2027-01-01.md). Die fachliche Priorisierungsreihenfolge bleibt bestehen; ältere Vorschläge sind keine laufenden Aufträge.

## Verbindliche fachliche Neupriorisierung – 27.12.2026

Entscheidung des Projektinitiators. Diese Reihenfolge ersetzt die A/B/C-Priorisierung vom 24.12. für die weitere experimentelle Entwicklung; das ursprüngliche Raster bleibt als Recherchehistorie erhalten. Kein Auftrag zu neuen Inferenzläufen, Modellinstallationen oder Produktivänderungen.

| Rang | Entwicklungsblock | Bezug zur ursprünglichen Recherche |
| --- | --- | --- |
| 1 | Bestehende fünf experimentelle Stränge abschließen, fachlich validieren und bei bestandenem Gate integrieren: SAM 3, Pose Estimation, HOI, Scene Graph Generation, Visual Feature Matching | Nr. 1, 2, 3 sowie SAM/Pose |
| 2 | Entitätserschließung und ereignisorientierte Wissensanreicherung (sechs Use Cases, siehe unten) | Nr. 17, 18, 22 und Nr. 9 als Datierungshypothese |
| 3 | Visual Place Recognition als spezialisierte Erweiterung des Visual Feature Matching | Nr. 8 |
| 4 | Objektzählung (CountGD versus deduplizierte SAM-Instanzen) | Nr. 7 |
| 5 | Kleidungsanalyse: explorativer Test auf historischen Darstellungen | Nr. 10 |
| 6 | Provenienzkette und Objektbiografien | Ergänzung 27.12. |
| 7 | Zeitzeugenaussagen mit Sammlungsobjekten verknüpfen | Ergänzung 27.12. |
| 8 | Vollständigkeitsprüfung mit Python / OpenRefine | Ergänzung 27.12. |
| 9 | Logisch-semantische Prüfung mit LLMs | Ergänzung 27.12. |
| 10 | Gegenwartsbezug | Ergänzung 27.12. |
| 11 | Lebenswelt und Alltag | Ergänzung 27.12. |
| Danach | GraphRAG und ColBERT / Late Interaction als zusätzliche Suchpfade | Roadmap |

Die nachträglichen Ergänzungen 6–9 sind entsprechend der Besprechungsreihenfolge
nummeriert; 10 und 11 wurden ausdrücklich benannt. Maßgeblicher laufender Status
und fachliche Kurzdefinitionen: [Roadmap](ROADMAP.md).

### Rang 1: Abschluss und Integration

Stand 27.12. abends: Modellforschung weitgehend abgeschlossen, produktive Integration und geometrisches VFM-Ablationsgate offen. [Aktueller Pilotabschluss](SAM3_PILOT_2026-12-21.md#rang-1--forschungsstand-und-vfm03-abschluss-27122026). Keine weiteren Modellbenchmarks vorgesehen; bestehende Ganzbild-Pfade bleiben erhalten.

Für VFM03 bzw. dessen Anschlussauswertung explizit den Mehrwert der SAM-Regionen abtragen: (A) ursprüngliche Ganzbild-Vektoren DINOv3 ViT-L/16 und SigLIP2 Giant ohne SAM, (B) SAM3-Motivausschnitt-Retrieval, (C) Kombination. Identische bzw. vergleichbare Galerie, Kandidatenbudgets und geometrische Verifikation (SIFT/XFeat*) verwenden; objektübergreifend echte Vorlagen-, Objekt-, Motiv- und Ortsbeziehungen, Fehlmatches, Recall und Aufwand getrennt bewerten. Kontrolltransformationen und Quelltreffer nicht als Discovery-Erfolg werten. Vorhandene Ganzbild-Vektoren bei identischer Modell-/Vorverarbeitungskonfiguration wiederverwenden. Ziel ist nachzuweisen, wann SAM3 zusätzlich nötig ist, nicht seine Notwendigkeit vorauszusetzen. Keine Produktionsfreigabe durch den Benchmark allein.

Iconclass (Nr. 11) bleibt eine optionale, noch zu evaluierende Ergänzung der SAM-Motiverschließung (Mehrwert gegenüber GND, etwa heraldische Motive), kein eigener priorisierter Entwicklungsstrang.

### Rang 2: Entitätserschließung und CIDOC-CRM-kompatible Ereignisse

Die bestehende ereignisorientierte CIDOC-CRM-kompatible Wissensstruktur erweitern, nicht durch einen neuen inkompatiblen Graphen ersetzen. Zeitspannen, Akteure (Personen und Organisationen) sowie Orte sind der fachliche Schwerpunkt. Herstellung, Erwerb, Besitz, Aufnahme, Darstellung usw. und die jeweilige Rolle von Beteiligten unterscheiden. Ausgangspunkt sind die vorhandenen Pilotobjekte (1.898 eindeutige Datensätze, ENT_00). [Aktueller ENT-Pilotbefund](ENT_PILOT_2026-12-27.md): Der strukturierte Datierungspilot 2.2 ist abgeschlossen. 2.1 läuft auf dem normalen Hetzner-Server. ENT_03A/B zeigen 251 Fälle mit unterschiedlichen Feldlängen und offene Fragen zur Herkunft der Akteursbezüge. Originalexport und Import prüfen. ENT_03C ist als Kandidatensuche vorgesehen.

**Bestandsbereinigung**

- **2.1 Akteure harmonisieren:** Namensvarianten, Dubletten, falsche bzw. widersprüchliche GND-Zuordnungen erkennen; Entity Resolution/Reconciliation und Linking auf fachlich passende Normdaten, vorhandene Beziehungen zu Ereignissen und Objekten vollständig erhalten. OpenRefine, optional LLM-gestützte Prüfung, vorhandene GND-Referenzen als Evidenz statt als Wahrheit; Zusammenführung nur nach Prüfung. Nr. 22 liefert methodische Ansätze (z. B. Splink); eigentliche Objektdubletten bleiben ein verwandter, nicht separat priorisierter Fall.
- **2.2 Datierungen harmonisieren:** vorhandene freie und normierte Werte einschließlich exakter Tage, Jahresintervalle, Jahrhunderte, Jahrtausende und unscharfer Angaben normalisieren; Original, Granularität, Unsicherheit und Ereignisbezug bewahren. Keine Scheingenauigkeit oder Normdatenpflicht. ENT_01A/B: deterministische Python-Regeln primär (692/692 nichtleere Slots der 622 unterschiedlichen Rohwerte im Pilot nach Monatsregel, 1.232/1.244 Jahresgrenzen gleich, übrige 12 vereinbar); HeidelTime in strukturierter Pilotkonfiguration kein zusätzlicher Auflösungserfolg, separat für Fließtexte in Use Case 2.4 vorsehen. Keine automatische Verengung; unabhängige Validierung und produktive Implementierung offen.
- **2.3 Orte harmonisieren:** Namensvarianten und Dubletten erkennen, GeoNames/GND abgleichen, vorhandene Ortsangaben ggf. anhand belegter anderer Felder präzisieren; Koordinaten und historische räumliche Genauigkeit beachten. Aufnahme-, dargestellten, Herstellungs- und andere Orte nicht gleichsetzen. OpenRefine als möglicher Bestandsbereinigungspfad.

**Erkennung und Gewinnung zusätzlichen Wissens**

- **2.4 Named Entity Recognition in bestehenden Textquellen** (Nr. 17, GLiNER2 und Alternativen; HeidelTime als gesonderter Kandidat für Zeitangaben in Fließtexten):
   - **2.4a** ausschließlich vom Museum erfasste Objekt-Metadaten als strukturierter Gesamtkontext (z. B. JSON).
   - **2.4b** erweiterter Gesamtkontext aus Museums- und KI-generierten Objekt-Metadaten, Herkunft strikt getrennt.
   - **2.4c** verknüpfte weiterführende Text-/RAG-Quellen, zunächst vorhandene Website-Texte, später auch digital vorliegende Texte, PDFs und weitere Literatur. Die bestehende Text-Objekt-Verknüpfung in Sammlung Online KI (Branch `weiterlesen-v104`, PostgreSQL `docs.v_weiterlesen`, `docs.v_text_gnd`) ist Ausgangspunkt, bisher vorrangig thematisches Weiterlesen; keine automatische Übertragung aller Aussagen eines thematisch zugeordneten Artikels auf das Objekt. Quelltext, Feld/Passage, Evidenz, Entitätstyp, Zuordnung und Review getrennt halten.
- **2.5 KI-gestützte Entitätsidentifikation und Hypothesengenerierung:** neues, nicht bereits in den Metadaten enthaltenes Wissen als überprüfbare Hypothese ableiten.
   - **2.5a** multimodales Reasoning und ggf. externe Recherche/Quellenabgleich.
   - **2.5b** spezialisierte Modelle, z. B. visuelle Datierung (Nr. 9, Blind Dates als Kandidat), Ortserkennung (Nr. 8; eigener spezialisierter Anschlussversuch auf Rang 3).
   - **2.5c** sammlungsinterner Abgleich mit belegten Vergleichsobjekten, einschließlich geometrischer Bildwiedererkennung aus Rang 1.
- **2.6 Ereignis-, Rollen- und Beziehungserkennung:** erkannte Entitäten und Zeitspannen logisch zu den jeweiligen CIDOC-CRM-Ereignissen und Rollen verknüpfen, Konflikte prüfen, Belege und Unsicherheit erhalten. Bereits bei 2.1–2.5 erkennbare Beziehungen als Rohbefunde miterfassen; Rückkopplungen zur Disambiguierung zulassen. Fachlich eigenständig, technisch keine strikt lineare Einmal-Pipeline.

Alle Schritte getrennt evaluieren; Normdaten-Match, Namensähnlichkeit, räumliche Nähe oder KI-Hypothese sind nicht automatisch historische Identität. Keine automatische Überschreibung, Zusammenführung oder produktive Graphänderung. Erst nach fachlicher Review freigeben. Modellkandidaten sind keine bestätigten Lösungen.

### Rang 3–11 und nachgelagerte Sucharchitektur

- **3:** Visual Place Recognition auf Basis der Erkenntnisse aus VFM, zusätzlich Referenzbestand bekannter (zunächst bevorzugt historischer) Orte und verifizierte Orts-/Georeferenzhypothesen; methodische Überschneidungen mit 5b/5c bewusst wiederverwenden.
- **4:** Objektzählung separat gegen deduplizierte SAM-Instanzen evaluieren, Überdeckungen und kleine Details berücksichtigen.
- **5:** Kleidungsanalyse auf historischem, medienübergreifendem Material explorativ testen; moderne Trainingsdomänen nicht ungeprüft übertragen.
- **6–11:** Provenienzkette, Zeitzeugenaussagen, Vollständigkeitsprüfung, logische/semantische Prüfung, Gegenwartsbezug, Lebenswelt und Alltag. Fachliche Kurzdefinitionen siehe [Roadmap](ROADMAP.md); eigenständige spätere Arbeitspakete, keine Freigabe zur automatischen Datenänderung.
- **Danach:** GraphRAG als eigener Retrieval-Pfad über graphgestützte Evidenz, getrennt von der Entitätsanreicherung und kompatibel mit der vorhandenen Graphstruktur; ColBERT / Late Interaction für feinere Text-/Passagensuche, ggf. BGE-M3-Mehrvektoren als erster Vergleich (im bestehenden Service `return_colbert_vecs=False`, derzeit nicht produktiv). Beide gegen die vorhandenen Suchpfade evaluieren. Keine feste Reihenfolge innerhalb dieses nachgelagerten Paares.

### Zurückgestellt (keine neue eigenständige Pilotpriorität)

Nr. 4 Tiefenschätzung, 5 Materialsegmentierung, 6 Schadenserkennung, 12 biologische Artbestimmung, 13 historische Kartenanalyse, 14 numismatischer Stempelvergleich, 15 3D-Rekonstruktion (bereits verwandte Arbeit in Pixel Berlin), 16 OCR/HTR/Layout, 19 Handschriftenvergleich, 20 visuelle Dokumentvektorisierung (ColPali/ColQwen; getrennt von 4c und ColBERT-Textsuche), 21 OMR. Nr. 11 nur als mögliche SAM-Erweiterung, Nr. 9 in Rang 2 enthalten.

## Ursprüngliche Recherche vom 24.12.2026

## Ausgangspunkt

Die AI Museum Pipeline erzeugt bereits deterministische Bildmerkmale, Bild- und Text-Embeddings (u. a. DINOv3, SigLIP2, BGE-M3), Captions, auditierte Schlagwörter und optionale Normdaten-/Interpretationsanreicherungen. Spezialisierte Modelle können zusätzliche, unabhängig prüfbare Evidenz liefern. Dieses Dokument hält die Ergebnisse einer breiten Recherche und die anschließende fachliche Priorisierung fest; Modellnennungen sind Testkandidaten, keine nachgewiesenen Sieger.

Die ursprünglichen Nummern bleiben erhalten. Ranking nach Entscheidung des Projektinitiators:
- **A / Ja:** testen (7 Vorschläge).
- **B / Naja:** möglicherweise relevant, zunächst zurückstellen (9 Vorschläge).
- **C / Nein:** derzeit nicht passend genug, dokumentiert lassen (6 Vorschläge).
Innerhalb einer Stufe ist noch keine verbindliche Reihenfolge festgelegt. Die Nummern entsprechen der ursprünglichen Recherche, nicht einer Rangfolge nach Modellleistung.

## A – Testen

| Nr. | Modul | Kandidaten / Ansätze | Möglicher Erschließungsgewinn und Prüfung |
| --- | --- | --- | --- |
| 1 | Human-Object Interaction Detection (HOI) | [SL-HOI](https://github.com/MPI-Lab/SL-HOI/), DA-HOI, HOIster | Person–Handlung–Objekt-Tripel mit Bildregionen; z. B. Person hält Schirm. Auf historische Fotos, Grafik und Verdeckungen prüfen; sichtbare Interaktion von vermuteter Handlung trennen. |
| 2 | Scene Graph Generation | OvSGTR, OmniSG, geometriebasierte Relationen; deterministische SAM-Geometrie als Baseline | Bildmotiv-Instanzen über räumliche oder semantische Kanten verbinden. Geometrisch messbares links/rechts/überlappend von interpretierten Beziehungen trennen; Präzision der Kanten prüfen. |
| 3 | Bilddetailvergleich und Motivwiedererkennung | [ArtMiner](https://enherit.enpc.fr/artminer/), DINOv3-Patch-/SAM-Crop-Vektoren, RoMa v2, SSCD | Wiederkehrende Bildelemente, Druckvorlagen, Ausschnitte, Varianten und visuelle Bezüge über Objekte hinweg; Retrieval-Recall, Fehlmatches und geometrische Verifikation prüfen. Keine automatische Ableitung historischer Vorlage oder Urheberschaft. |
| 8 | Visual Place Recognition | [Revisit Anything](https://github.com/AnyLoc/Revisit-Anything), DINO-Patch-Matching, RoMa v2, optional GeoCLIP | Wiedererkennung von Straßen, Plätzen und Gebäuden über Epochen und Perspektiven hinweg; georeferenzierte Vergleichsbestände, Top-k-Ortstreffer und geometrische Evidenz. Ortshypothese statt ungesicherter Georeferenz. |
| 17 | Named Entity Recognition und Relation Extraction | GLiNER2, GLiNER-Relex, Flair Historic German, HIPE | Personen, Orte, Organisationen, Ereignisse und explizite Beziehungen in vorhandenen Texten; Quellfeld, Textspanne, Entitätstyp, Relationsrichtung, optional Normdatenkandidaten. Entity-/Relation-F1 und historisches Deutsch prüfen; keine hypothetischen Beziehungen als Fakt. |
| 18 | Temporale Analyse | HeidelTime als regelbasierter Kandidat | Zeitangaben, Intervalle, relative Datierungen und Ereignisbezüge aus Texten. Datierung der Herstellung, dargestellten Ereignisse, Erwerbung und Dokumentation voneinander trennen. Normalisierung (auch ungenauer Angaben), Kontextbezug und Fehler messen. |
| 22 | Record Linkage | Splink, probabilistischer Feldabgleich; textuelle und visuelle Kandidaten zusätzlich | Zusammengehörige Datensätze, mögliche Dubletten oder Mehrfachaufnahmen; Evidenz pro Feld, Konflikte, Kandidatenpaare. Paar-Präzision/Recall und Review-Aufwand; keine automatische Zusammenführung. |

## B – Vielleicht relevant

| Nr. | Modul | Kandidaten / Ansätze | Nutzen und offene Frage |
| --- | --- | --- | --- |
| 4 | Monokulare Tiefenschätzung | Depth Anything 3 | Vorder-/Mittel-/Hintergrund, räumliche Staffelung. Relative Bildtiefe, keine metrische Objektvermessung; Domain-Gap bei Karten, Grafik und flachen Objekten. |
| 6 | Schäden / Erhaltungszustand | ARTDET, ArtInsight, material- und schadensspezifische Modelle | Sichtbare Risse, Flecken, Abrieb und mögliche Schäden; Fachvalidierung, Bildbedingungen und Fehlalarme entscheidend. Keine konservatorische Diagnose. |
| 7 | Objektzählung | CountGD, Vergleich mit deduplizierten SAM-Instanzen | Anzahl sichtbarer Motive, Wiederholungen und Menschenmengen; Zählfehler bei Überlagerung, kleinen Bilddetails und dichtem Muster messen. |
| 9 | Visuelle Datierung | Blind Dates, historische Bilddatierungsmodelle | Zeitintervalle als Hypothese, z. B. anhand historischer Bildmerkmale; mit sicher datierten eigenen Objekten kalibrieren. Aufnahmezeit, dargestellte Zeit und spätere Reproduktion trennen. |
| 10 | Kleidungsanalyse | Fashionpedia-orientierte Modelle | Kleidungsstücke, Teile und Attribute; historische Kleidung fällt möglicherweise außerhalb moderner Trainingsdaten. |
| 12 | Biologische Artbestimmung | BioCLIP 2 | Taxonomische Kandidaten für Naturalia und Tier-/Pflanzendarstellungen; taxonomische Ebene und Unsicherheit ausweisen, historische Illustration gesondert testen. |
| 13 | Historische Kartenanalyse | MapReader, mapKurator, Allmaps | Kartenbeschriftungen und Geometrien erkennen, Orte und historische Karten verknüpfen; teils Training oder menschliche Kontrollpunkte erforderlich. |
| 14 | Numismatische Stempelanalyse | DIEGEST, stempelspezifischer Bildvergleich | Stempelgleichheit, Prägevarianten und Detailähnlichkeit; fachlich bestätigte Vergleichspaare und Abgleich von Vorder-/Rückseiten erforderlich. |
| 15 | 3D-Rekonstruktion | SAM 3D Objects | Hypothetische Form aus Einzelbildern; generativ erschlossene Rückseiten ausdrücklich von Messdaten unterscheiden, kein Ersatz für 3D-Digitalisierung. |

## C – Derzeit nicht weiterverfolgen

| Nr. | Modul | Kandidaten / Ansätze | Potenzieller Nutzen |
| --- | --- | --- | --- |
| 5 | Materialsegmentierung | [Apple Dense Material Segmentation](https://github.com/apple-aiml-research/ml-dms-dataset) | Materialanmutung je Region; sichtbare Oberflächen sind kein sicherer Materialnachweis. |
| 11 | Ikonografische Klassifikation | Iconclass, ArtDL | Ikonografische Klassenzuordnung; je nach Trainingskorpus starke fachliche/zeitliche Einschränkung. |
| 16 | Spezialisierte OCR/HTR und Layoutanalyse | Kraken, eScriptorium, Transkribus, PaddleOCR-VL | Textregionen, Lesereihenfolge, Transkription und Konfidenzen. Bestehende Text-/Transkriptionswege bleiben unangetastet. |
| 19 | Handschriftenvergleich | visuelle Writer-Retrieval-Modelle | Ähnlichkeit von Schriftproben als Kandidaten, keine gesicherte Autorenzuschreibung. |
| 20 | Visuelle Dokumentenvektorisierung | ColPali, ColQwen, Argus-ColQwen, Qdrant-Multivector | Retrieval anhand von Layout, Text und Abbildungen; zusätzlicher Dokumenten-Suchpfad. |
| 21 | Optische Musikerkennung (OMR) | Audiveris | Metadaten zu Notendokumenten; derzeit kein priorisiertes Anreicherungsmodul. |

## Bereits separat diskutierte Bezugsmodule

Diese zwei Module sind nicht Teil der nummerierten 22 Vorschläge:
- **SAM 3 – laufender experimenteller Entwicklungsstrang:** lokalisierte Motive, Masken, Scores, Rohprompts, Begriffsharmonisierung und Normdatenkandidaten. Noch zu validieren: tatsächliche Maskenqualität, GND-Entscheidungen und Suchnutzen. Vorhandene Rohdaten nicht überschreiben.
- **Pose Estimation – Testpotenzial neben SAM:** anatomische Keypoints, Sichtbarkeit/Konfidenz, Körperkonfiguration, ggf. abgeleitete Haltungsklassen und Pose-Vektoren für medienübergreifende Suche. Kandidaten: RTMPose/ViTPose mit HumanArt-Training, SDPose-OOD, Sapiens 2 und SAM 3D Body; RF-Keypoint beobachten, Verfügbarkeit von Code/Gewichten vor Test prüfen. Fotos, Zeichnungen, Gemälde, Skulpturen und Negativfälle getrennt bewerten. Eine Einzelaufnahme belegt keine Bewegungssequenz.

## Fachliches Zielbild

Die priorisierten Module ergänzen nicht nur vorhandene Objektbeschreibungen, sondern eröffnen potenziell neue Beziehungen: Person–Gegenstand–Handlung, Motiv–Motiv, Bild–Bild, Bild–Ort, Entität–Ereignis, Ereignis–Zeit und Datensatz–Datensatz. Das kann später neue Suchpfade und Graph-Beziehungen ermöglichen. Neo4j ist eine mögliche nachgelagerte Nutzung, nicht Voraussetzung der Anreicherung.

## Architektur und Pilotierung

- Datengenerierung in AI Museum Pipeline, Datenpräsentation und Suchintegration nachgelagert (z. B. Sammlung Online KI); weiterhin museumagnostische, optional aktivierbare Module mit Profilen.
- Rohbefund, Modellversion/Revision, Eingabe-Referenz, Bildregion/Textspanne, Konfidenz, Herkunft, Review-Status und abgeleitete Interpretation getrennt speichern. Objekt- und Bild-IDs aus dem jeweiligen Museumsprofil; Inventarnummer als institutionsbezogener Verbindungsschlüssel, nicht als universell eindeutige Bild-ID.
- PostgreSQL als mögliche persistente Referenzschicht; Qdrant für zusätzliche Vektoren, OpenSearch für lexikalische Suche/Normdaten, Neo4j für ausgewählte Relationen. Keine Änderung produktiver Tabellen, Collections oder Graphen durch Pilotierung ohne gesonderte Freigabe.
- Mit bestehenden Pilotobjekten beginnen, kleine repräsentative Stichproben inklusive Medienwechsel und Negativfällen festlegen, pro Modul Baseline und Qualitätsmaß definieren. Mehrwert gegenüber vorhandenen Captions, Schlagwörtern und Embeddings explizit messen.
- Vor Modellwahl tatsächliche Gewichte/Code, Lizenz (inkl. institutioneller Nutzung), Hardwarebedarf, Reproduzierbarkeit und Eignung für historische Daten prüfen. Lokale Inferenz bevorzugen, wenn praktikabel; Aufwand/Kosten vor einem größeren Lauf abschätzen.
- Keine automatische Normdatenannahme, Quellenüberschreibung oder Zusammenführung von Objekten. Menschliche Prüfung und Unsicherheit bleiben sichtbar.

**Historischer Status (24.12.2026):** Recherche-Backlog vor den nachfolgenden experimentellen Piloten. Die damalige A/B/C-Einordnung ist nicht mehr die operative Reihenfolge; siehe Neupriorisierung vom 27.12. und aktuellen SAM3-Pilotbericht.
