# Potenziale zusätzlicher Bild- und Textanalysemodule
Stand: 24.12.2026 · Ideensammlung und Priorisierung, kein Implementierungsauftrag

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

**Status:** Recherche-Backlog mit fachlicher Priorisierung. Keine Implementierung beauftragt, keine neuen Tests gestartet und keine Modellqualität auf den eigenen Museumsdaten für diese 22 Vorschläge nachgewiesen. Die Testreihenfolge innerhalb A wird erst bei der jeweiligen Pilotplanung entschieden.
