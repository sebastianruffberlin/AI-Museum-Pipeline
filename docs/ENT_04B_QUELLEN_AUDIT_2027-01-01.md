# Objekt-Dimensionen, KI-Quellen und Vollständigkeits-Audit (01.01.2027)

**Laufstatus aktualisiert im [Pilotabschluss 02.01.2027](ENT_STATUS_2027-01-02_FINAL.md):** R2 einschließlich Qwen3.6-Zweitpass (242 ok, 8 truncated) und Merge abgeschlossen, 10.769 Texte; 2.4b-Kandidatensuche und LINK_FINAL01 abgeschlossen. Feldselektion und Audit-Befunde bleiben unverändert. 2.4c ausdrücklich pausiert.

Ergänzung zu [ENT-Status und Übergabe](ENT_STATUS_2027-01-01.md) und
[Roadmap](ROADMAP.md). Grundlage sind der tatsächliche 1.898er Pilotbestand,
die private CONTEXT01-Stichprobe, die R1/R2-Quellmanifeste sowie das Ergebnis
von OBJ_KI_AUDIT01. Die folgenden Zahlen beschreiben den Pilotbestand und
nicht die gesamte Sammlung oder den Stand einer öffentlichen Suchoberfläche.
Keine privaten Objekttexte oder institutionellen Schwerpunktdefinitionen
werden hier veröffentlicht.

## 1. Objektbezogene Dimensionen und Zuständigkeit

Die Dimensionen sind fachliche Gruppen; eine SQL-Spalte, ein JSON-Pfad,
eine wiederholbare Relation und ein Suchvektor sind nicht dasselbe.
Ein Objekt ist nicht einfach eine flache Tabelle mit 50 gleichartigen
Pflichtfeldern. Eine leere optionale Relation ist kein Beweis für einen
fehlgeschlagenen Lauf.

| Dimension | Vorhandene bzw. vorgesehene Inhalte | Verwendung für ENT und Suche |
|---|---|---|
| Originalidentität | Objekt-ID, Inventarnummer, Sammlung, Sammlungsbereich, Objektgattung, Verweise | Schlüssel und Facetten, keine freie NER für IDs |
| Originalerschließung | 19 Kernfelder (siehe 2.4a), Titel, Personen, Orte, Datierung, Material, Technik, Maße, Schlagworte, Beschreibung und Kontext | 2.4a; Originalbelege mit Feld und Offset; bestehende strukturierte Verknüpfungen bewahren |
| Datierung | Strukturierte Originalangaben und normalisierte Zeitintervalle | 2.2 separat; NER-ZEIT im Freitext, danach Normalisierung |
| Bilder und Bildanalyse | Bilder, technische Merkmale, Farben/LAB, Farbnamen, Bildvektoren | eigene visuelle Retrieval- und Facettendimension; keine NER numerischer Merkmale |
| KI-Bildbeschreibung | master_caption, res_qwen, res_gemma | alle drei in R2; Quellen getrennt, redundante Erwähnungen nicht als unabhängige Evidenz werten |
| KI-Textprojektionen | text_visuell, text_kontext | bestehende Suchdimensionen; keine zusätzliche NER in R2 |
| Transkription | transkription, Vorhandenseinsflag | 2.4b; nur vorhandene Texte, OCR ist kein kuratorisches Original |
| KI-Schlagworte | Stichwort, Status, Cluster, Normdatenkandidaten/IDs/Namen, Verarbeitungs- und Auditinformationen | strukturiert übernehmen, nicht nochmals freie NER; Normdatenstatus differenzieren |
| Institutionelle Schwerpunkte | Lauf, Objektbefund/Synthese, Zuordnung, Status, Hauptbegründung, weitere Detail-/Judge-Begründungen | Synthese und ausgewählte Hauptbegründungen in 2.4b; restliche Felder bleiben eigene Dimension |
| Machine Heart / Wirkungslesarten | Lauf, Lesarten, Begründungen, Evidenz, Status und PAD-Dimensionen | interpretative Perspektive; in R2 keine NER, keine Löschung der Daten |
| Vektorsuche | dense Bild- und Textvektoren, sparse Textvektoren | Retrieval, kein Beleg für eine Entität |
| Neue experimentelle Bildpfade | SAM3-Motive/Regionen, VFM-Retrieval, ggf. Pose/HOI/Scene Graph | gesonderte Initiativen, nicht als bereits vollständig integrierte Objektfelder darstellen |
| Extrahierte Entitäten | 2.4a Original, 2.4b KI, später 2.4c externe Texte | Span/Typ/Quelle, getrennt von Identitäts-Linking; erst nach Abnahme in Suchindex/DB |
| Weitere Ausbaupfade | Provenienzketten, Zeitzeugenaussagen, externe Quellen, Relationen und Graph | künftige separate Schritte; nicht als bereits befüllte Felder behaupten |

Die vorhandene physische Speicherung ist nicht gleichbedeutend mit bereits
freigeschalteter Filter-, Such- oder Detailseitenfunktion. Diese Zuordnung
muss in der Sammlung-Online-KI separat geprüft werden.

## 2. Warum 2.4b R2 anders als R1 läuft

R1 erfasste 18.458 verschiedene Texte, 74.103 Text-Referenzen und
10.225.839 einzigartige Zeichen. Die Inventur ergab:

| R1-Quelle | Vorkommen | Objekte | Zeichen (Vorkommen, nicht dedupliziert) |
|---|---:|---:|---:|
| caption (legacy) | 0 | 0 | 0 |
| master_caption | 1.898 | 1.898 | 3.212.325 |
| res_qwen | 1.898 | 1.898 | 2.893.653 |
| res_gemma | 1.898 | 1.898 | 2.052.383 |
| text_visuell | 1.898 | 1.898 | 1.105.169 |
| text_kontext | 1.898 | 1.898 | 611.373 |
| transkription | 1.294 | 1.294 | 357.980 |
| keyword | 63.319 | 1.898 | 538.520 |

R1 war ein zu breiter technischer Start. Besonders die Schlagworte werden
bereits in einer normdatenorientierten Pipeline verarbeitet; NER wäre hier
weder ein Ersatz für deren GND-Zuordnung noch eine sinnvolle Wiederholung.
R2 ist die bewusst eingeschränkte Quellenliste:

| R2-Quelle | Vorkommen | Entscheidung |
|---|---:|---|
| master_caption | 1.898 | Haupttext, fest |
| transkription | 1.294 | fest, soweit vorhanden |
| res_qwen | 1.898 | bewusst zusätzlich: Synthese kann Eigennamen wegglätten |
| res_gemma | 1.898 | bewusst zusätzlich: gleicher Grund und Modellkomplementarität |
| schwerpunkt_synthese | 1.898 | auch bei null positiven Zuordnungen; Lauf-Objektbefund |
| schwerpunkt_begruendung | 2.140 | Hauptbegründungen zu grünen/gelben Zuordnungen |

In Summe 11.026 Vorkommen, 10.769 eindeutige Texte. Gegenüber R1 sinkt
die Zahl der eindeutigen Texte um 7.689 (41,7 %). Die Textlänge und damit
die Rechenzeit sinken nicht notwendigerweise proportional. Exakt gleiche
Texte werden einmal verarbeitet und mit Provenienz auf alle Quellvorkommen
zurückgeführt. Kein Zusammenwerfen der Quellen in ein anonymes Textfeld.

Ausgeschlossen: legacy caption, text_visuell/text_kontext (abgeleitete
Projektionen bleiben für bisherige Suche erhalten), freie NER auf
Schlagwortzeilen, rote Schwerpunktzuordnungen, verschachtelte
Schwerpunkt-Detailbegründungen, separate Judge-Begründungen und sämtliche
Machine-Heart-Texte. Das ist eine Scope-Entscheidung, keine Aussage,
dass diese Felder generell keinen fachlichen Nutzen besitzen.

## 3. CONTEXT01: Potentialprüfung Schwerpunkte und Machine Heart

Die gezielte 30er-Stichprobe (10 heterogen, 10 Schwerpunkt, 10 Machine
Heart) soll Quelltypen verstehen, nicht Modellqualität oder populationsweite
Recall-Raten schätzen. Privat ausgewertet wurden 867 Textvorkommen mit
116.824 Zeichen aus mehreren Quellarten.

### Institutionelle Schwerpunkte

- 30 Synthesen (15.390 Zeichen), darunter 9 ohne Zuordnungen.
- 51 positive/vorgeschlagene Zuordnungen: 37 grün, 14 gelb.
  Hauptbegründungen 17.726 Zeichen.
- 148 verschachtelte Detailstrings (14.420 Zeichen); Judge-Begründungen
  9.528 Zeichen. Kein befülltes separates detail.belege unter diesen 51.
- Synthese und Hauptbegründung können zusätzliche benannte Bezüge tragen.
  Tiefer verschachtelte Erläuterungen sind häufig repetitiv oder metasprachlich.
- Relevante Fehlerarten sind ungestützte Namensvervollständigung, neue
  historische Ereignisbehauptung, chronologischer Widerspruch, OCR-Konflikt
  und bereits über Normdaten abgedeckte Benennungen. Auch grün ist keine
  Gewähr für richtige Fakten.
- Deshalb Aufnahme der zwei Textarten mit Quellstatus; kein automatisches
  Hochstufen der extrahierten Namen zu verifizierten Museumsfakten.

### Machine Heart / Wirkungslesarten

In der Stichprobe: 187 Lesart-Zeilen, davon 156 grün, 9 gelb, 22 rot.
In den 165 grünen/gelben Zeilen: Lesartaussagen 15.586 Zeichen,
Begründungen 26.371 Zeichen und 257 Evidenzstücke mit 17.803 Zeichen.
Die Evidenzquellen verteilen sich auf master_caption (111), Bild (80),
Beschreibung (37), historischen Kontext (17), Titel (6), Material (6).
204 Belege haben die Rolle support, 53 context. Die 165 Lesarten verteilen
sich auf die Scopes depicted_scene 53, composition 41, overall 25, person
18, atmosphere 10, historical 8, relation 7, material 3.

Diese Texte dienen vor allem der Interpretation und Wirkung, speisen sich
teilweise bereits aus erfassten Feldern und lieferten in der gezielten
Potentialprüfung keinen hinreichend eigenständigen verlässlichen
Entitätengewinn. R2 lässt sie deshalb aus. Die Dimension bleibt eigenständig
werthaltig für Objektanzeige, Exploration und interpretatives Retrieval.
Keine F1-Messung, keine Verallgemeinerung über alle Machine-Heart-Texte.

## 4. OBJ_KI_AUDIT01: Haben alle Objekte ihre KI-Läufe durchlaufen?

Read-only Bestandsprüfung über alle 1.898 Objekte; 14 Tabellen/Relationen
und 192 Profileinträge einschließlich 14 Zeilenmarkern, also 178
objektbezogene Feldpositionen. Letztere sind nicht 178 unabhängige
Pflichtfelder. Geprüft wurden Ergebnispräsenz, Null/Leerzustände,
Abdeckung und systematische Objektgruppen, nicht semantische Qualität
oder die tatsächliche Historie sämtlicher Jobs.

| Stufe / Dimension | Ergebnis |
|---|---|
| Caption | 1.898/1.898; beide Rohmodelle und Master vorhanden |
| Transkription | 1.294 positiv / 604 negativ; Flag und resultierende Präsenz konsistent, alle Flags parsebar |
| Visuelle und kontextuelle Textprojektionen | jeweils 1.898 |
| KI-Schlagworte | 63.319 Zeilen, 1.898 Objekte, 54.704 grün, 8.208 rot, 407 gelb |
| GND-Metadaten an Schlagworten | 40.864 ID- und 40.869 Namensbelegungen; nicht jede Zeile muss eine ID haben |
| Schlagwort-KI-Verfahrensfelder | llm2, llm4, audit1–5 auf allen Zeilen; llm3 auf 8.919 (konditional, nicht pauschal fehlend) |
| Bildvektoren | DINOv3-L (1.024) und SigLIP2 giant (1.536), je 1.898 |
| Textvektoren BGE-M3 (1.024) | Basis/Erschließung/visuell/kontext je 1.898; Fließtext 1.893 |
| Sparse Textvektoren | 9.485 vorhandene Textzeilen vollständig abgedeckt |
| Schwerpunkte | 1.898 Laufnachweise |
| Machine Heart | 1.898 Laufnachweise; 1.896 mit Lesarten |
| Numerische Bild-/Farbmerkmale | 1.898 |
| Farbnamen | 1.712 vorhanden; 186 ohne |

Vektoren: 13.281 von rechnerisch 13.286 Dense-Einträgen. Die fünf
Fließtext-Ausnahmen haben weder Beschreibung noch Kontext: legitime
fehlende Eingabe, nicht automatisch ein nachzuholender Lauf. Die Prüfung
bestätigt gespeicherte Abdeckung, keine Tensorwerte/semantische
Vektorqualität und keinen Live-Abgleich gegen Qdrant oder OpenSearch.

### Systematische Lücken und Nacharbeit

1. **186 Objekte ohne Farbnamen**, obwohl alle numerischen Farbmerkmale
   vorliegen. Deterministische Nachbearbeitung über vorhandenes Mapping
   (`services/farbnamen/farbnamen_mapping.py`) prüfen; Null von legitimer
   Leerliste unterscheiden. Kein erneuter Bild- oder LLM-Lauf nötig.
2. **186 andere Objekte ohne Schlagwort-Modellmetadaten**: 6.077 Zeilen;
   bei den betroffenen Objekten fehlen diese Metadaten über alle
   Stichwortzeilen. Die Gruppen von 1 und 2 überschneiden sich nicht.
   Provenienz-/Versionsinformation prüfen und nur aus belegbaren
   Quellen nachtragen; keine erfundene Modell-ID und kein pauschaler Rerun.
3. **Zwei Machine-Heart-Objekte** mit Laufnachweis, aber weder Lesart noch
   Begründung für Nicht-Lesart. Gezielte Diagnose statt Gesamtwiederholung.
   Fünf weitere Objekte haben Nicht-Lesart-Begründung und Lesarten; mögliche
   gültige unterschiedliche Sichtweisen/Runstände untersuchen.
4. Machine Heart: 9.011 Lesart-Zeilen, 7.483 in gültiger Sicht und 7.482
   PAD-Zeilen. Die Differenz von einer Zeile gezielt aufklären.
   Drei konfigurierte optionale Felder (preferred_label, reading_mode,
   concept_role) sowie sichtbare findings/situations sind durchgehend leer;
   kein Beweis für einen unterbrochenen Gesamtjob. PAD-Sicht hat Labels.
5. Alte Statusindikatoren sind nicht belastbare Fortschrittsmessung:
   processed ist nur 190-mal befüllt; leere jobs und batch-progress-Zeilen
   allein beweisen weder Vollständigkeit noch Abbruch. Ergebnis- und
   Laufmarker sind hier maßgeblich.

### Schwerpunkt-Abdeckung genauer

Verteilung der Anzahl aller Zuordnungen je Objekt: 349 ohne, 577 eine,
547 zwei, 225 drei, 135 vier, 49 fünf, 13 sechs, 3 sieben; insgesamt 3.230
Zeilen an 1.549 Objekten. Davon ältere ungeprüfte Regelzuordnungen auf 677
Objekten, 1.071 ältere score/treffer-Zeilen. LLM-Begründungen: 2.159 Zeilen
an 1.397 Objekten. Grün: 1.340 Objekte; gelb: 378; rot: 19 (mehrere Status
je Objekt möglich, nicht addieren). 2.140 grüne/gelbe Hauptbegründungen
sind in R2 eingefroren. 349 ohne Zuordnung sind kein Nachweis fehlender
Schwerpunktläufe; alle 1.898 haben einen Laufnachweis.

Originalfelder sind historisch heterogen; nach der Präsenzdefinition
des Audits u.a. Personen 678, Datierung 1.271, Beschreibung 1.883,
Kontext 750. Diese Werte sind keine semantische Vollständigkeitsquote
und nicht direkt mit GOLD00s alphanumerischem Feldtest vergleichbar.

**Gesamturteil:** kein Anzeichen, dass eine gemeinsame große Objektgruppe
die gesamte bisherige KI-Pipeline noch nicht durchlaufen hat. Drei
begrenzte Nacharbeitskohorten, weitere kleine Konsistenzfragen und
optionale/bedingt leere Felder. Keine Reparatur oder DB-Schreiboperation
durchgeführt. Laufnachweis bedeutet nicht automatisch fachlich korrekten
Output.

## 5. Weitergabe an Suche, Graph und Detailseite

Für anschließende Entwicklung der Sammlung Online KI:

- alle Quellen getrennt halten: museum_original, KI-Quellfeld,
  spätere externe Quelle; Quelle, Modell, Version, Status und Belegstelle
  an jedem Kandidaten erhalten;
- Originalnormdaten und vorhandene GND-Schlagworte vorrangig übernehmen;
  NER erzeugt Erwähnungen, keine eindeutige Identität. Entity Linking
  bleibt ein eigener Schritt;
- ein deduplizierter Text kann auf mehrere Quellen/Objekte zurückverweisen;
  mehrere LLM-Varianten sind keine unabhängigen historischen Belege;
- Suchsignale und überprüfte Facetten getrennt behandeln; KI-Interpretation
  und KI-Entitäten als solche kenntlich machen;
- 2.4a und 2.4b zuerst fertigstellen und Ergebnisse integrieren/auswerten;
  2.4c separat mit Dokument-/Chunk-Provenienz. Keine neue Modellrunde
  oder erneuter pauschaler KI-Vollauf aus diesem Audit ableiten.

Stand: 01.01.2027. Die Audit-Gesamtläufe und R2-Inferenz sind verschiedene
Arbeitsschritte; die hier dokumentierte Bestandsprüfung bedeutet nicht,
dass der laufende ENT-R2 bereits abgeschlossen ist.
