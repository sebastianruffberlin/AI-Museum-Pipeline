# ENT – konsolidierter Arbeits- und Übergabestand (01.01.2027)

**Aktualisierung 02.01.2027:** Maßgeblicher aktueller Arbeitsstand ist der [Pilotabschluss LINK_FINAL01](ENT_STATUS_2027-01-02_FINAL.md). Die historischen Befunde dieses Dokuments bleiben erhalten; 2.4a/2.4b abgeschlossen, 2.4c pausiert, QA11–16 läuft.

**Historischer Checkpoint. Aktuelle Fortführung und korrigierte Laufstände: [Gesamtstand 02.01.2027](ENT_STATUS_2027-01-02.md).**

**Stand zum damaligen Checkpoint.** Zeitraum seit Commit
`04787f1b8153006fb7bdb963de9aec8530a5b21d` (30.12.2026).
Die nachfolgenden Statusentscheidungen ersetzen ältere Aussagen, dass GOLD100
menschlich abzunehmen oder BENCH100 zwingend vor dem 1.898er Lauf zu absolvieren
sei. Der Initiator hat bewusst einen pragmatischen, vollständig automatisierten
Versuchs-Vollauf gewählt. Das ist keine produktive Qualitätsabnahme und keine
Freigabe zum Schreiben in Sammlungs- oder Suchdatenbanken.

**Quellen:** private Ergebnisarchive, tatsächliche Betreiber-Logs und geprüfter
Paketquellcode; keine direkte Live-SSH-Sicht. Keine Objekttexte, Inventarnummern,
private Topics-Wissensbasis, TEST-Einzellabels, API-Schlüssel oder Rohantworten in
diesem öffentlichen Repository. Zahlen sind aggregierte Pilotbefunde, keine
allgemeinen Modellbenchmarks. Zeitstand: letzter übermittelter Log am 01.01.2027
vormittags; nicht automatisch fortgeschrieben.

## 1. Überblick: was ist fertig, was nicht?

| Block | Status | Anschluss |
|---|---|---|
| 2.1 Akteure / 2.3 Orte strukturieren | wartet | Originalexport mit IDs und Rollenbeziehungen |
| 2.2 strukturierte Datierungen | Forschungsbefund abgeschlossen | Python-Regeln; keine automatischen Änderungen |
| GL01–05/25, BERT01, DICT01–03, LLM01/R2, GL06, TIME01, COMP01/FUSE01, CASC01 | abgeschlossen, TOP10-Proxy | keine neue Modellrunde |
| GOLD01–04a | 100 ausgewählt, 60/60 technische Annotationen gültig (1 Unicode-Reparatur) | private Kandidaten |
| GOLD04b DEV | automatisierte Prüfläufe abgeschlossen, technische Ausschlüsse dokumentiert | Silver |
| GOLD04b TEST80 | paralleles Paket erstellt, erneute Volladjudikation nicht nachgewiesen und nicht mehr erforderlich für den Vollauf | vorhandene drei Stimmen verwenden |
| SILVER100 | technisch erstellt, 100 Objekte | nicht menschliches Gold, nicht unabhängiger Benchmark |
| BENCH100 | nicht ausgeführt | nicht als Voraussetzung für aktuellen Pilot-Vollauf; optional spätere Diagnose |
| 2.4a FULL01 Hetzner | GL2 wiederverwendet, SBB 1.898/1.898, Baseline erstellt | 10 SBB-Feldfehler ausgewiesen |
| 2.4a FULL01 Netcup | läuft zuletzt 182/250 ok (letzte Fortschrittsanzeige) | Ergebnisexport und Merge auf Hetzner offen |
| 2.4b erste Fassung | abgelöst, breite Feldselektion bewusst korrigiert | alte Checkpoints erhalten |
| 2.4b R2 Hetzner | Quelle eingefroren, GL2 gestartet, 41 alte Checkpoints übernommen | GL2/SBB/Fusion und Netcup-Plan |
| 2.4b Netcup / Merge | noch nicht gestartet/abgeschlossen gemeldet | nach R2-Baseline und Abschluss des 2.4a-Gemma-Laufs |
| 2.4c externe Textquellen | offen | eigener Quellstrom, Chunking und Evidenz |
| Vollständigkeits-Audit OBJ_KI_AUDIT01 (Rang 8) | abgeschlossen | Farbnamen, Provenienz und zwei MH-Ausnahmen gezielt klären |
| produktiver Import / Linking / Graph | offen | getrennte Entscheidungen, keine ungeprüfte Übernahme |

## 2. Forschungsergebnisse und Konsequenzen

Die älteren Einzelbefunde bleiben gültige Entwicklungsdiagnostik:
[Gesamtbefund 30.12.](ENT_04A_CASC01_GOLD03_BEFUND_2026-12-30.md),
[GL06/TIME01/COMP01/FUSE01](ENT_04A_GL06_TIME01_COMP01_FUSE01_BEFUND_2026-12-30.md),
[DICT02](ENT_04A_DICT02_BEFUND_2026-12-30.md),
[Statusreview](ENT_04A_STATUS_REVIEW_2026-12-29.md).
TOP10 umfasst zehn bewusst textreiche Objekte, 19 Felder, 525 explorativ
LLM-annotierte feine Spans; 315 grobe Kernspans. 4/10 Beschreibungen gekürzt,
166/1.898 im Bestand mit explizitem Kürzungsvermerk. Aus diesen Ergebnissen
keine unabhängige Modellrangfolge ableiten.

- GLiNER2 alle Labels im Feldmodus ist die effiziente breite Arbeitshypothese.
  GL06: 64,17% Exact-F1 auf TOP10, ca. 107 s/10; andere GL2-Konfigurationen
  hatten bis 68,91% Proxy-F1. Einzeltags/Gruppen langsamer und rauschanfälliger;
  klassenspezifische Schwellen (70,44% auf derselben Stichprobe) in-sample,
  nicht übernehmen. GL2.5 konnte GL2 nicht schlagen.
- Klassisches NER: Flair German Large 74,96% Core-F1/409,3 s und SBB 71,72%/
  129,8 s im Feldmodus auf TOP10. Flache Tagger sind im verschachtelten
  Vergleich benachteiligt; SBB als sparsamer Gegenkanal, Flair Referenz.
  Historic-Randzeichen stark relevant; CPU-INT8 langsamer und speicherintensiver,
  AjMC kein überzeugender Zusatznutzen. Keine weitere Modellrunde.
- Voll-GND DICT02: 8.680.601 Dokumente, vier Indizes, 4.138 Kandidaten,
  nur 7,35% grobe Proxy-Präzision ungefiltert. Aho-Corasick vor OpenSearch
  technisch sinnvoll, nicht als ungefilterte NER-Ausgabe. Kuratierte Straßen
  als Spezialsignal; breite GND-Lexika für späteres Linking, Sachbegriffe
  separat. Bestehende GND-IDs aus Original/Schlagworten nicht verlieren.
- GL2 ZEIT Freitext 81,11% Exact / 90,32% Relaxed Proxy-F1, HeidelTime und
  Regex schwächer; Datumsregeln für strukturierte Felder beibehalten;
  Normalisierung nach Extraktion getrennt. NuExtract R2 57,92% Feld-F1,
  zehn Trunkierungen/240; Objektkontext stark schwächer; Qwen 62,36%,
  Gemma direkt 69,93% (6.453 s/10 TOP10). Keine neuen LLM-Arme.
- CASC01 vollständig, 80/80 logische Aufrufe, Judge 1.876 s + Nachsuche
  2.893 s. Nachträglicher GL02+Filter-Schnitt 72,67% und +Recall 73,46%
  Proxy-F1 sind **kein valider GL2-only-Judge-Versuch**: der Judge sah ursprünglich
  2.080 Poolkandidaten. Direkte lokale Zweitextraktion statt Übertragung
  dieser scheinbaren Filterleistung. Keine naive Union.

## 3. Zweit- und Drittmeinung und tatsächlicher Methodenentscheid

Gemini und Claude haben den Stand am 30.12. unabhängig voneinander anhand
einer Statusunterlage kritisch bewertet; Claude ausdrücklich ohne Repo,
Rohdaten, TEST-Labels oder Gemini-Review. Beide sind zugleich
Modellfamilien der Referenzannotation (möglicher korrelierter Bias).
Übereinstimmend: TOP10-Proxy kein Gold, identischer Prompt kann gemeinsame
Auslassungen erzeugen, 20 DEV zu klein für 13 frei gefittete Schwellen +
Router, TEST-Trennung, faire Core-Flattening-/Span-/Feldmengen- und
Struktur/Freitext-Metriken, Objektcluster-Bootstrap bei späterer Messung,
GL2+SBB schlanke Basis, optional selektive Gemma, kein weiterer
Modellzirkus. Beide warnen vor extrapolierten CPU-Laufzeiten aus TOP10,
unterschiedlichen Hosts und unkritischer Übernahme von KI-Kontext.

Vorgeschlagene human-blind Audits, Schwellen, Signifikanz- und
Wirtschaftlichkeitsgates waren Empfehlungen, keine Messwerte.
Der Initiator entscheidet: **keine menschliche Annotation, keine weitere
umfangreiche Gold-/TEST-Validierung jetzt, Vollauf nach bester begründeter
Architektur ohne OpenRouter.** Öffentliche Qualität bleibt unbewiesen.
Das operative Vorgehen ist nicht der hypothetische P2-Judge, sondern GL2,
SBB/kuratierte Straßen und selektive unabhängige Gemma-Direktextraktion
mit konservativer Fusion, kein generativer Negativveto. BENCH100
bleibt ein mögliches späteres, klar als Silver-Vergleich deklariertes
Experiment. Keine TEST-basierte Parameteranpassung. Für einen späteren
Benchmark sind Fixierung der Konfiguration, Peer-Family-Bias,
Nesting, Span-/Typ- und Feldmengenmetriken, getrennte Challenge-/repräsentative
Strata, Mindest-Supports, Objektcluster-Intervalle und realer Aufwand zu beachten.
Keine präzisen Durchsatz-/Qualitätsversprechen für 300.000 Datensätze.

## 4. SILVER100 – tatsächliche Konsolidierung

Siehe [historisches GOLD04/BENCH100-Design](ENT_04A_GOLD04_BENCH100_PLAN_2026-12-30.md).
100 Objekte aus 1.898, TOP10 ausgeschlossen. 20 DEV/80 TEST, 70/30
repräsentativ/Challenge, Duplikatgruppen im Sampling-Frame reduziert.
GOLD03 59 reguläre PASS + eine separat nachweisbare kanonische NFC/NFD-Reparatur,
keine semantische Korrektur. Union 2.319 Kandidaten (DEV 397/TEST 1.922),
6.274 Stimmen, 1.595 einstimmig clear, 724 nicht einstimmig clear.
Die fünf Bridge-Objekte hatten 109 gemeinsame Spans, zehn Unsicherheits-
Dissense; die Modellübereinstimmung allein ist kein Gold-Nachweis.
Kosten der 60 erfolgreichen GOLD03-Aufträge gemäß Manifest: Astra
4,63045 USD, Fable 12,09791 USD, Neon 8,77657 USD, zusammen 25,50493 USD;
fehlgeschlagene Versuche und Diagnoseaufrufe zusätzlich. GOLD04b DEV
verbrauchte weitere API-Mittel. Der Vollauf verwendet diese Referenz offline.
GOLD04b DEV: 8/8 Blindaufträge, 84 Felder; 80 gemeinsam technisch gültig,
4 technische Ausschlüsse. 4 vollständige Objekte, 8 ursprünglich leere
Felder. Originalunion 80, Blindunion 82, paarweiser Exact-Agreement
0,913907; 4 neue gegen Originalunion, davon 0 durch beide Blindstimmen,
2 ursprüngliche nicht wiedergefunden. Kein Wahrheits-/Recall-Schätzer.

DEV-Judge 216 zu prüfende Kandidaten; 0 weitere offene bekannte primäre/Tie-
Aufträge am Ende, 0 Judge-Technikausschlüsse. Ledger: 185 ungeprüfte
Konsensfälle, 19 reject, 155 accept, 5 replace, 37 unresolved.
Strict 155, extended vor abschließender Konfliktprüfung 340,
4 Blind-Technikausschlüsse. Reproduzierbare Wiederaufnahme nach
API-401/Netzfehlern: bestätigte HTTP-Fehler separat, unklar bezahlte
Requests nicht blind wiederholen; bezahlte Antworten persistieren;
strukturelle Korrekturen nur nachvollziehbar, technische Ausschlüsse nicht
als fachliche Negativbeispiele. Ein hängender Tie-Auftrag archiviert und
gezielt neu gestartet; Abschluss gemeldet. Keine weiteren bezahlten
Annotatoraufrufe für den Vollauf.

FULL01 `gold_finish.py`: DEV aus gespeicherten Judge-Accepts + ungeprüftem
Konsens; TEST aus ursprünglicher Annotation mit mindestens zwei klaren
Stimmen, **keine neue TEST-Adjudikation**. Paarweise unzulässige
Überlappungen/Typkonflikte markieren und aus akzeptierter Referenz herausnehmen.

| Partition | Objekte | accepted | ambiguous |
|---|---:|---:|---:|
| DEV | 20 | 332 | 8 |
| TEST | 80 | 1451 | 11 |
| Gesamt | 100 | 1783 | 19 |

Hostlog: SILVER100 COMPLETE 100.
Status `AI_SILVER_NOT_HUMAN_GOLD`. Keine unabhängig bestätigten negativen
Felder, keine Modelltrainingslabels als Wahrheit, kein TEST-F1 gemessen.
Unterschiedliche DEV/TEST-Referenzverfahren ausdrücklich getrennt berichten.
Der historische Arbeitstitel GOLD100 ist keine Qualitätsbehauptung.

## 5. FULL01 2.4a – operative Extraktionshypothese

1.898 ×19 eingefrorene Originalfelder, Quell-SHA256
`9a71e860b812039e8841797a82c96e6f2d32d4b496adc787f1552e3b3b19441c`.
Originalfelder: objektbezeichnung, titel, kurztitel, ort, masse, materialien,
techniken, material_technik_bemerkungen, personen, funktionen_der_personen,
ereignisse_zu_personen, datierung, datierung_von, datierung_bis,
ereignisse_zur_datierung, ort_zeit_bemerkung, schlagworte, beschreibung,
kontext. 13 feine Klassen: PERSON, ORT, ORGANISATION, UNTERNEHMEN, BAUWERK,
STRASSE_PLATZ, ADRESSE, ZEIT, EREIGNIS, VERANSTALTUNG, WERK, PRODUKT, MARKE.

- GL2 `fastino/gliner2-multi-v1` Revision
  `ce747d79a8e362d3dee0b0b26d1201f7f1a8615a`, gliner2 2.1.0,
  gemeinsam alle englischen Typen, Fenster 128/32 Wörter, Floor .3,
  operative Schwelle .5. Hetzner ein Thread. Keine Klassenkalibrierung.
- SBB originaler Checkpoint/native REST-Decoder und Vokabular aus BERT01;
  PER/LOC/ORG als Kernstimme; exakt gleicher Core-Span stützt feinere
  GL2-Klasse, nur bei strukturierten Personen-/Ortsfeldern eigenständige
  SBB-Spans unmittelbar angenommen. Kein frei erfundener Confidence-Score.
- Kuratierter Straßenkatalog, verfügbare historische Aliasfelder, reversible
  Normalisierung zum Originaloffset; IDs nur Linking-Kandidaten. Kein
  erneuter GND-Vollscan. Deterministische Datumsregeln auf drei
  strukturierten Datierungsfeldern, nicht auf sämtlichem Freitext.
- Fusion: `accepted` bei GL2 >=.5, ausgewählten Regeln bzw. unabhängiger
  Unterstützung; `candidate` für unbestätigte/gering bewertete Spans;
  `ambiguous` für nicht aufgelöste Konflikte. Deduplizierung nach Feld,
  Typ und exaktem Offset; explizite Nesting-Positivliste. Bei konkurrierenden
  Typen nicht still zusammenführen. Originale Quellen/Methodenevidenzen
  behalten. Gemma-only bleibt Kandidat, kein Veto aus Nichttreffer.
- Dissent-Routing: Konflikte, geringe Scores, spezielle Klassen, SBB/
  Straßen-Dissens, lange Leerfelder; maximal ein Freitext je Objekt,
  250 insgesamt. Gemma 4 12B Q4_0, llama.cpp build 10298 (15586e2d7),
  12 Threads, ctx 12288, Schema erzwungen und exakte Offsetvalidierung.
  Lokale Inferenz, keine OpenRouter-API; kein blinder Recall-Zweitpass.
- Per-Objekt-/Per-Job-Checkpoints, Quell- und Modellmanifest, Wiederaufnahme;
  offline Modellruntimes und lokaler Straßenkatalog. Keine PostgreSQL-Writes.

Host 31.12.: 10/10 Unit-Tests, Quelle/Silver100 geprüft, GL2 COMPLETE
wiederverwendet. SBB zunächst PackageNotFoundError transformers-Metadaten
in nativer Umgebung, Hostpatch zur Metadatenbehandlung, dann Smoke PASS;
SoMaJo Deprecation ist Warnung. Zehn Feldfehler beim gesamten SBB-Lauf
(exaktes Token-Alignment, u.a. Unicode), keine stille Normalisierung;
Felder sichtbar als Fehler, andere Modelle bleiben verfügbar.
SBB 1.898/1.898. Baseline 1.898, 4.147 eligible Felder, 250 ausgewählt,
Straßenkatalog verfügbar. Netcup-Input SHA256
`c73bce575065f92b0e88c79d4f977e34638db9c546b16dc06e1175dcd8a2807e`.
Netcup 01.01. zuletzt 182/250 ok; keine finale Ergebnisdatei oder Merge
bis zum Dokumentationszeitpunkt nachgewiesen. Nicht schon als fertig melden.

Nach Abschluss: Netcup-Output auf Hetzner transferieren, Jobplan-Hash und
Abdeckung prüfen, `entities.jsonl`, `SUMMARY.json`, Ergebnis-ZIP erzeugen.
Erst danach 2.4a/2.4b-Vergleich. Private Resultate dienen der späteren
Integration, nicht bereits produktive Daten.

## 6. 2.4b – endgültige Quellen und aktueller R2-Lauf

[Quellenentscheidung, Stichprobenbefund und Datenfeldkatalog](ENT_04B_QUELLEN_AUDIT_2027-01-01.md).
Erste Fassung deduplizierte 18.458 Texte/74.103 Referenzen, enthielt zu viele
redundante Captions und Keywords. Daraufhin die institutionellen Schwerpunkte
und Machine Heart anhand Repo-Design und 30 realen Objekten untersucht.
Endgültig nur sechs Quellen, Thema-Kontext stets gesondert markieren.
Originaler Run erhalten, kontrolliert angehalten, erfolgreiche
Checkpoint-Reuse nur exakter Text + alte Quellhashes + Modell-/Runtime-/
Code-Konfiguration, keine Wiederverwendung nach Zeilenindex.
Vorhandene GND-Keywords sind separate Referenz, kein neuer NER-Input.
Keine semantische Gleichsetzung nur über Surface-Übereinstimmung.

| Quelle | Vorkommen |
|---|---:|
| master_caption | 1898 |
| res_qwen | 1898 |
| res_gemma | 1898 |
| transkription | 1294 |
| schwerpunkt_begruendung (gruen/gelb) | 2140 |
| schwerpunkt_synthese | 1898 |
| Summe | 11026 |
| einzigartiger exakter Text | 10769 |

Reduktion der einzigartigen Texte um 41,66% gegenüber R1. 257 Textvorkommen
durch exakte Deduplizierung eingespart (nicht normalisiert).
Alte Snapshot-SHA `3eae16b932aa780095c42a970dc50a5e208a9bf4e57df15d6026f0a505633603`,
R2-Dokumente `5ea9773fc24003a6326b92bbc6580489a0e59d648719e11d158f5c7b433f181a`,
Themes-Snapshot `96fc15f817f56e80c4e11ace310bc3b6920d1b725940958ed0ddaae9c089b952`.
Quelle FROZEN, fünf lokale Tests bestanden (inkl. Migration/Offsets),
tatsächliche Stichprobe 81 ausgewählte Thementexte erfolgreich selektiert.
Hetzner nach Upload: SOURCE VERIFIED, CACHE MIGRATION gl2 reused 41,
SMOKE gl2 3, PROGRESS gl2 1/10769 errors 0. Kein weiterer gemeldeter Stand.
GL2/SBB und Straßenfusion wie FULL01, kein Datumskurzschluss für KI-Texte.
Danach maximal 250 unterschiedliche Texte auf Netcup, höchstens ein
eskalierter Text pro Objekt, shared inference lock. Gemma ist zweite Stimme,
kein Judge-Veto. Noch keine gemeldete Netcup-Inputdatei.

Für Merge: jedes NER-Ergebnis auf seine konkreten Referenzen/Quellen
zurückführen. Identische Zeichenfolgen aus mehreren Quellen sind nur
ein Inferenzauftrag, aber mehrere belegte Erwähnungen. Topic-Referenzen
immer Kontextkandidaten; auch accepted dort keine bestätigte Objekt-Tatsache.
Separater Vergleich gegen 2.4a und normalisierte grüne GND-Keyword-Oberflächen
(keine Identitätsauflösung). Kategorien original_surface, gnd_surface,
caption_surface, new_context_candidate, new_ki_surface. Output bei
Merge `entities_ki.jsonl`, `SUMMARY.json`, Vergleich `COMPARISON.json`
und `relations.jsonl` (provenance-tragende Mention-Referenzen, **keine**
bereits extrahierten semantischen Relationen). Keine DB-Writes.

## 7. Anschluss und Integration

1. laufende FULL01-/R2-Stufen abschließen; Logs, ZIP-SHA, Fehlfelder, Merge
   und Referenzabdeckung sichern. Keine Wiederholung bereits gültiger Aufträge.
2. Quellgewinn 2.4a vs. 2.4b nach Objekt, Feld, Typ und Mention/SURFACE getrennt
   berichten; Wiederholung, neue Erwähnung und neue **Identität** nicht
   gleichsetzen. Quellenkonflikte und nur KI-gestützte Hypothesen sichtbar.
3. Entity Linking (GND/GeoNames/Straßen) und Rollen/Ereignisse getrennt
   entwickeln; keine automatische Faktverknüpfung. Strukturfelder mit
   Original-ID-Export abgleichen. 2.4c erst nach entwickeltem Text-/Quellenvertrag
   und separater Kostenplanung; längere Texte brauchen Chunking mit Offsets.
4. Vollständigkeitslücken beheben, OpenSearch/Qdrant-Inventar separat gegen
   PostgreSQL prüfen. Keine Vermengung mit aktuellem NER-Vollauf.
5. Sammlung Online KI soll später explizite Daten, KI-Nennungen, Kontext,
   Linking-Kandidaten, geprüfte Identitäten, Quellen- und Prüfstatus getrennt
   in Suche/Facetten/Detail, Provenienz, Objektbeziehungen, Karte/Timeline
   darstellen. Bestehende Vektoren/BM25/Schlagworte sind separate Suchsignale.
   Kein neuer Frontend- oder Index-Deploymentauftrag aus dieser Dokumentation.
6. Roadmap 3–11 bleibt unverändert: VPR, Zählung, Kleidung, Provenienz,
   Zeitzeugen, Datenvollständigkeit, Logikprüfung, Gegenwartsbezug, Alltag;
   GraphRAG/ColBERT danach. Für die Vollständigkeit liegt nun ein erster
   tatsächlicher technischer Audit vor, nicht bereits die gesamte fachliche
   Bestandsbereinigung.

## 8. Reproduzierbarkeit und verfügbare private Pakete

Die AIO-Pakete und Hostartefakte sind in der privaten Arbeitsumgebung
bzw. beim Betreiber; nicht in diesem öffentlichen Repo enthalten.
Die Host-SBB-Reparatur und lokal geänderte Adapter müssen vor einem späteren
Reproduzierbarkeitsfreeze separat gesichert werden. Keine Behauptung, dass
der generische öffentliche Workflow diese Experimente bereits implementiert.
Versions-/Hash-Gates und öffentliche Methodenbeschreibung dienen zur
Orientierung, nicht als Ersatz für die private Datenbasis.

- ENT_04A_GOLD04B_AIO.zip, ROBUST.zip, TEST80_PARALLEL.zip;
  FULL01_AIO.zip (mit Hostpatch); Netcup Input/Output pro Run.
- ENT_04B_AIO.zip (abgelöst); ENT_04B_R2_AIO.zip SHA256
  `186f6da88b91a63198671832161138ce1cdeb11cfed4247ee444513ff1a07229`.
- OBJ_KI_AUDIT01.zip SHA256
  `7a02cf8a1c67385ba67a509d999bfb054f2d118c50ac625f92736ecc7a4c4755`;
  Ergebnis-ZIP `86a1b2653de7c1e67104920913a4a6f4c46b0895e82c644fed6c49faf7561204`.
- Laufkennung ent_04a_full01_01, ent_04b_01 (historisch), ent_04b_02
  (R2), obj_ki_audit01. Logs FULL01.log, FULL01_GEMMA.log,
  ENT_04B_R2.log, AUDIT.log. Private Pfade, Schlüssel und Rohdaten nicht
  in öffentliche Doku übernehmen.

**Entscheidung:** laufende Extraktion abschließen, keine neue Modell-/Goldrunde,
keine produktive DB-Freigabe. Dieses Dokument ist Übergabe, kein Startauftrag
für weitere Inferenz oder API-Kosten.
