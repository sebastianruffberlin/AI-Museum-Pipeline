# Roadmap

**Statusvorrang:** [HANDOVER](../HANDOVER.md), [STATUS](STATUS.md) und [Entscheidungen](DECISIONS.md). Historische Versuchspläne unten sind keine neuen Laufaufträge.

## Erledigt

- modulare Python-Pipeline und Profil-Architektur;
- CPU/GPU-Referenzdeployment;
- manueller Clean-Room-Reproduzierbarkeitsnachweis;
- unbeaufsichtigtes Installer-MVP;
- Public-Release-Bereinigung des Referenzprofils;
- SSRF-Härtung des Embedding-Service, Docker-Build-Context-Absicherung,
  Entkopplung institutionsspezifischer Installer-Defaults.

## Als Nächstes

- finales Security- und Dependency-Audit der öffentlichen Historie;
- erstes öffentliches `v1.0.0`-Release;
- weitere Hardware-Profile;
- optionale öffentliche API-/Frontend-Schicht;
- breitere Referenz-Fixtures und Ende-zu-Ende-Demodaten.

## Experimentelle Erweiterungen – priorisierte Roadmap (Stand 02.01.2027)

**Aktuelle Übergabe:** [Pilotabschluss ENT und Objekt-QA 02.01.2027](ENT_STATUS_2027-01-02_FINAL.md), [aggregierte Artefaktbefunde](ENT_PILOT_AGGREGATES_2027-01-02.json), ergänzend [Vorarbeiten seit 30.12.2026](ENT_STATUS_2027-01-01.md) und [Objekt-Dimensionen, 2.4b-Quellen und KI-Audit](ENT_04B_QUELLEN_AUDIT_2027-01-01.md). Die experimentellen Volläufe sind keine produktive Qualitätsabnahme.

Die nachfolgende Reihenfolge betrifft die experimentelle Weiterentwicklung; die
Release-Aufgaben oben bleiben bestehen. Details, Modellkandidaten, ursprüngliche
Nummern und alle zurückgestellten Vorschläge:
[Neupriorisierung und fachliche Use Cases](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#verbindliche-fachliche-neupriorisierung--27122026).
Priorisierung ist keine automatische Produktions- oder Compute-Freigabe.

### Zielbild und Auswahl der Verfahren

Im Zentrum des **multimodalen musealen Wissensraums** steht das einzelne
Sammlungsobjekt mit seinen musealen Kerndaten und seinem Digitalisat.
Für jeden Versuch fragen wir, welche zusätzlichen Informationen sich mit KI
oder algorithmischen Verfahren systematisch über verschiedene Sammlungen
hinweg gewinnen lassen. Eine konkrete Forschungsfrage kann den Nutzen zeigen.
Entscheidend ist, ob das Verfahren auch bei weiteren Objekten trägt.

- **Beschreiben und messen.** Bildbeschreibungen, Transkriptionen, Farben,
  Bildregionen, Vektoren und Ähnlichkeiten machen verschiedene Aspekte
  vergleichbar. Eine rechnerische Nähe allein belegt keine Identität.
- **Erschließen und interpretieren.** Begriffe und Normdaten, emotionale
  und atmosphärische Lesarten (Machine Heart) sowie kuratorische Schwerpunkte
  ergänzen einander. Jede Lesart behält ihre eigene Begründung.
- **Verknüpfen.** Beziehungen im Bild und zwischen Objekten, historische
  Akteure, Orte und Ereignisse verbinden Einzelbefunde zu Objektbiografien
  und gesellschaftlichen Zusammenhängen.

Die Pipeline hält Quelle, Beobachtung, Berechnung, Interpretation und
Prüfentscheidung unterscheidbar. Dazu gehören auch Zwischenstände wie
Qwen- und Gemma-Beschreibungen vor der Master-Caption, Motivvorschläge,
Prompts, Masken, Bewertungen und verworfene Kandidaten. Herkunft,
Modell- oder Regelversion, Unsicherheit und Prüfstatus bleiben nachvollziehbar.
Erfolg bemisst sich am belegbaren Erkenntnisgewinn gegenüber dem Bestand.

Die **AI Museum Pipeline** erzeugt und prüft Daten und Beziehungen.
**Sammlung Online KI** nutzt sie für Suche und Darstellung. So kann die
Pipeline belegte Stationen einer Objektbiografie liefern und die Website
daraus eine Karte erzeugen. Das ereignisorientierte Wissensmodell, eine
Neo4j-Projektion gemeinsamer Schlagworte und spätere GraphRAG-Versuche
erfüllen dabei unterschiedliche Aufgaben.

### Rang 1 – SAM3 und vier abgeleitete Verfahren: Forschung weitgehend abgeschlossen, Integration offen

- **SAM 3 / visuelle Teilmotivsuche:** explorativer Vollauf (1.898 Bilder),
  separate SAM-Rohdatenhaltung, GND-Vektorisierung, hybride Kandidatensuche und
  Pilot 09 abgeschlossen. [Aktueller Befund und entschiedene Zielpipeline](SAM3_PILOT_2026-12-21.md#operativer-stand-und-richtungsentscheidung--26122026-pilot-09-abgeschlossen):
  Originalmotiv + Gemma ohne umfangreichen Objektkontext, Qwen-Referee,
  versionsgebundene Deduplizierung und Checkpoints. Umsetzung und Regressionstest
  ausstehend; nach fachlicher Validierung kontrollierter Gesamtimport in die
  separate SAM-Datenhaltung. Keine produktive Integration. Iconclass bleibt eine
  optionale, noch zu evaluierende Ergänzung (kein eigener neuer Pilot).
- **Pose Estimation:** [POSE_01/02 technischer Befund](POSE_01_02_BEFUND_2027-01-02.md) aus gesicherten Originalarchiven; RTMW-M als
  Arbeitskandidat, fachliche Validierung und Datenvertrag für Keypoints und
  Haltungen offen.
- **Human-Object Interaction (HOI-01):** technischer Pilot abgeschlossen;
  PViC als Arbeitskandidat, SL-HOI selektiv; optionaler Recherche-/Relationskanal,
  keine Produktionsfreigabe.
- **Scene Graph Generation (SGG-01):** Pilot durchgeführt; RelateAnything ViT-S/16 als CPU-Arbeitskandidat,
  geometrische und semantische Relationen getrennt prüfen; keine Produktionsfreigabe.
- **Visual Feature Matching (VFM01–03):** VFM01/02 und VFM03 ausgewertet; sieben vollständige Einzelarme, vier Fusionen,
  DINOv3-S primär, DINOv3-L selektiv, SigLIP2 semantisch separat. SigLIP2-Giant
  bewusst nicht fortgesetzt; VFM03 nur Retrieval. Offenes Validierungs-/Integrationsgate: ursprüngliche Ganzbild-Vektoren
  DINOv3-L/SigLIP2 vs. SAM3-Motivausschnitte vs. Kombination, mit vergleichbarer
  geometrischer Verifikation (SIFT/XFeat) und gleichem Kandidatenbudget. Identische Motiv-, Objekt-,
  Vorlagen- und Ortsbeziehungen sowie Fehlmatches und Aufwand vergleichen;
  keine pauschale Notwendigkeit von SAM3 voraussetzen.

Pilotbefunde, offene Gates und Anschlussentscheidungen siehe
[SAM3-Pilotbericht](SAM3_PILOT_2026-12-21.md). Gemeinsames versioniertes
Datenmodell, SAM-A+B-Pipeline, vier optionale Module, Regression und kontrollierter
Integrationslauf sind ein separater Implementierungsblock. Keine neue Modellrunde
vorgesehen. Forschung zunächst mit Rang 2 auf der normalen CPU-Orchestrator-Instanz;
keine zusätzlichen Netcup-/GPU-Läufe für Rang 1 ohne neue Freigabe; der separat freigegebene QA-Lauf ist davon nicht betroffen.

### Rang 2 – Entitätserschließung (Personen/Organisationen, Orte, Datierungen)

**Aktuell 2.4a:** SILVER100 erstellt (20 DEV/80 TEST, kein menschliches Gold); FULL01 abgeschlossen mit Ausschlüssen: 76.153 Mentions auf 1.898 Objekten, davon 46.811 accepted, 31 Feldfehler, 5 Gemma-Trunkierungen. **2.4b:** R2 einschließlich Qwen3.6-MoE-Zweitpass und Merge abgeschlossen mit Ausschlüssen: 10.769 eindeutige Texte, 250 LLM-Aufträge (242 ok/8 truncated), 65.188 accepted/52.003 candidate/7.207 ambiguous. **Entity Linking:** LINK_FINAL01 abgeschlossen, 112.757 Objekt/Typ/Oberflächengruppen; 3.611 deduplizierte Objekt/Normdaten-ID-Vorschläge, 81 davon kontextgestützt (nicht verifiziert). Keine weiteren Linking-Runden auf Verdacht. **2.4c pausiert** bis neuer Auftrag. [Pilotabschluss 02.01.](ENT_STATUS_2027-01-02_FINAL.md) Für 2.1 und den
Normdatenabgleich in 2.3 warten wir auf den Originalexport mit den erwarteten
GND- bzw. GeoNames-IDs. Die
[Bestandsaufnahme und Pilotbefunde](ENT_PILOT_2026-12-27.md) betreffen
1.898 Objekte. Der Datierungspilot 2.2 ist bereits ausgewertet. Für die Bestandsbereinigung
in 2.1–2.3 ist OpenRefine als möglicher Vergleich zu Python vorgesehen. Bei geeigneter
Datenlage kommt Splink für die Dublettenprüfung infrage.

#### 2.1 Personen und Organisationen harmonisieren

1. Schreibweisen und Namensvarianten erkennen, etwa „Otto Bismarck“ und „Otto von Bismarck“.
2. Prüfen, ob mehrere Einträge dieselbe Person oder Organisation bezeichnen. Gleichnamige Akteure auseinanderhalten.
3. Bestehende GND-Verweise auf Fehler und Widersprüche prüfen und fehlende Verweise vorschlagen.
4. Erst nach fachlicher Prüfung zusammenführen. Lokale IDs, Originalnamen und sämtliche Objekt-, Rollen- und Ereignisbezüge nachvollziehbar erhalten.

**ENT_03A/B.** Bei 251 Objekten unterscheiden sich die Anzahlen der Einträge
in den vorhandenen Feldern für Namen, Rollen und Ereignisse. Auch bei den
übrigen 1.647 ist die Zuordnung fachlich offen. Die dort gefundenen 284
verschiedenen Zeichenfolgen sind keine verlässliche Akteurszählung.
Die drei geprüften öffentlichen Objektantworten reichen zur Rekonstruktion
der Beziehungen nicht aus.

**Nach Erhalt der Stammdaten.** Originalexport und Import auf Akteurs-IDs, Rollen,
Ereignisschlüssel und vorhandene Normdatenverweise prüfen. Danach ist
[ENT_03C](ENT_PILOT_2026-12-27.md#ent_03c--kandidatensuche-und-fachliche-prüfung)
als explorative GND-Suche über den gesamten Pilotbestand vorgesehen.
Ein Ergebnis ist noch nicht bestätigt. Keine automatische Zusammenführung.

#### 2.2 Datierungen harmonisieren

ENT_01A/B abgeschlossen. Python löste nach Ergänzung der Monatsregel alle
692 nichtleeren Positionen der 622 unterschiedlichen Rohwerte syntaktisch auf.
Bei 1.232 von 1.244 vergleichbaren Ereignispositionen stimmen die Jahresgrenzen
überein. Die übrigen zwölf Einzeljahre liegen innerhalb der Museumsintervalle.
Original, Granularität, Unsicherheit und Ereignisbezug erhalten. Keine automatische
Verengung. Unabhängige Validierung und produktive Umsetzung sind offen.
HeidelTime brachte hier keine zusätzlichen Auflösungen; TIME01 diente der separaten Freitextdiagnostik. Im abgeschlossenen Pilot kein HeidelTime-NER-Ersatz, Normalisierung separat.

#### 2.3 Orte harmonisieren und präzisieren

Ortsvarianten und Dubletten prüfen und mit GeoNames und GND abgleichen.
Titel oder Schlagworte können „Berlin“ etwa um das Brandenburger Tor als
dargestellten Ort präzisieren. Herstellungs-, Aufnahme-, Darstellungs- und
Fundort getrennt prüfen. Historische Ortsgrenzen und Genauigkeit erhalten.

#### 2.4 Bereits erwähnte Entitäten erkennen

Historischer Versuchsplan (bereits explorativ ausgeführt; kein neuer Auftrag). Vier Methoden auf identischen Textgrundlagen getrennt testen:
1. Wörterbuch-/Katalogsuche (Aho-Corasick vor OpenSearch; sowohl kuratierte Suchräume als auch **vollständige vier lokale GND-Indizes** in DICT02, ohne Berlin-Vorfilter. OpenSearch erst für gefundene Kandidaten; keine Identitätsbehauptung aus Texttreffer).
2. Klassisch trainierte BERT/RoBERTa/Flair-NER mit festem Labelset.
3. Schema-gesteuerte Zero-Shot-NER (GLiNER-Familie und vergleichbare Encoder).
4. Generative Extraktion mit LLM/Extractor-SLM (LLM01 R1 Gemma/Qwen und NuExtract R2 ausgewertet).
HeidelTime im Freitext diagnostisch geprüft (TIME01); keine erneute Modellrunde. Den zusätzlichen Ertrag und Fehlzuordnungen je Quelle perspektivisch messen.

- **2.4a** Alle musealen Objektfelder einschließlich Beschreibung und Kontext.
- **2.4b** KI-Quellstrom separat: master_caption, res_qwen, res_gemma, transkription, Schwerpunkt-Synthese und grüne/gelbe Schwerpunkt-Hauptbegründung. Exakt gleiche Texte einmal extrahieren, alle Herkunftsreferenzen bewahren. Keine zusätzliche NER auf vorhandenen GND-Schlagworten, abgeleiteten visuellen/kontextuellen Textprojektionen oder Machine Heart. [Quellenentscheidung und Audit](ENT_04B_QUELLEN_AUDIT_2027-01-01.md).
- **2.4c – ausdrücklich pausiert (02.01.)**. Perspektivisch Passagen aus verknüpften Textquellen per RAG, zunächst Website-Texte, später PDFs und Literatur. Bei „Weiterlesen“ den konkreten Objektbezug anhand der Passage prüfen. Thematische Nähe allein genügt nicht.

**ENT_04A – Vorbereitung für 2.4a.** Das [Offline-Skript](../experiments/ent_04a.py)
liest ausschließlich den musealen ENT_00-Export. Es erfasst je Feld die Anzahl
nutzbarer Texte und Zeichen, bewahrt Originaltext und Feldbezug und zieht
reproduzierbar 50 Objekte für eine unabhängige Prüfung. Der erste Vergleich
sucht in acht beschreibenden Feldern vierstellige Zahlen von 1000 bis 2999
und prüft, ob sie wörtlich in den drei Datierungsfeldern vorkommen. Zahlen
können andere Bedeutungen haben und innerhalb eines Datierungsintervalls liegen.

Als Nächstes Personen, Organisationen, Orte, Ereignisse und Zeitangaben
mit Textstelle und Zeichenpositionen annotieren. GLiNER2 und HeidelTime
gegen die geprüften Erwähnungen nach Typ und Feld bewerten (Präzision,
Recall, F1). Zusätzliche belegte Angaben gegenüber strukturierten Feldern
separat zählen. Ortsnennungen für 2.3 vormerken. Identität und Ereignisrolle
bleiben eigene Prüfschritte. 

**Stand 28.12.2026:** [ENT_04A_GL01 Pilotbefund](ENT_04A_GL01_2026-12-28.md).
Zehn inhaltsreiche Entwicklungsobjekte, 13 Klassen einschließlich Marken.
GLiNER2 lokal auf Hetzner, Einzelfelder 835 und Kontext 872 Fundstellen.
Kontext schneller, Qualität gegen ungeprüfte Vorannotation ähnlich. Benannte
Produkte, Marken und Ereignisse brauchen präzisere Abgrenzung. 166/1.898
Beschreibungen sind ausdrücklich gekürzt; Ursache offen. Ungekürzte Texte
für den nächsten Originalexport vormerken, auch für Rang 8.
**Ansatz 3:** GL01–GL05 (inkl. GL25) technische Exploration der sieben
Zero-Shot-Checkpoints abgeschlossen. [GL05 Gesamtbefund](ENT_04A_GL05_BEFUND_2026-12-28.md);
GLiNER2 breite Baseline, Multi21 weiterer Vergleichskandidat, Spezialklassen offen.

**Ansatz 2:** [BERT01 Befund](ENT_04A_BERT01_BEFUND_2026-12-28.md):
vier Modelle, fünf Testarme vollständig (Historic Large FP32/INT8, Flair,
HMBERT AjMC, SBB). Breite Kernklassen, explorative Vorannotation: Flair Feld
75.0 F1, SBB 71.7, bester GLiNER2-Arm 75.3; breites LOC-Mapping und
exakte Grenzen maßgeblich; keine unabhängige Qualitätsvalidierung.
Flair/SBB als Kernkandidaten, Historic Grenzproblem und INT8 kein CPU-Vorteil,
AjMC kein Zusatznutzen bei Datum/Werk. Keine naive Union. Technische
Reparaturen im Befund, finaler Hostcode noch separat zu sichern.

**Ansatz 1:** [DICT01 Befund](ENT_04A_DICT01_BEFUND_2026-12-28.md) – fünf Kataloge/15 Arme technisch vollständig. Kuratierte Straßensuche und Namen als Kandidatenpfad vielversprechend; ungefilterte globale Orts-/Organisationsaliassen mit deutlichen Fehlfunden. Historische Straßenaliasse und Kontextprüfung als Folgeoption; kein Produktionsentscheid.

**DICT02 (Entscheid 29.12.):** [Vollständiger GND-Baum vor OpenSearch](ENT_04A_DICT02_PLAN_2026-12-29.md). Personen, Organisationen, Orte und Sachbegriffe vollständig und getrennt, einschließlich Aliasnamen; Sachbegriffe separat vom NER bewerten. Teilautomaten auf Hetzner, keine vorzeitige geografische oder lexikalische Einschränkung, Kandidatennachschlag erst nach Scan. Lokal und auf Hetzner 5/5 Tests bestanden. **DICT02 COMPLETE, [Befund 30.12.](ENT_04A_DICT02_BEFUND_2026-12-30.md):** 8.680.601 Dokumente, 30,63 Mio. Varianteninsertionen, 4.138 Fundstellen über vier Indizes; 367,3 MiB Python-Peak-RSS, Export+Scan knapp 20 min. Drei NER-Indizes: 176/315 grobe Referenztreffer (DICT01 91/315), aber nur 7,35 % explorative Präzision. Gegenüber breiter Modellunion 7 zusätzliche Referenzspans. Technisch tragfähiger Kandidatenpfad, unselektierter Rohpool nicht produktionsreif; direkte ID-Nachschläge aus Katalogzeugen, klassen-/kontextabhängige Filter und Fusion im Rahmen COMP01/FUSE01 prüfen. Keine endgültige Modellentscheidung; Sachbegriffe separat.

**Ansatz 4:** [LLM01](ENT_04A_LLM01_PLAN_2026-12-29.md) – [R1 Befund](ENT_04A_LLM01_BEFUND_2026-12-29.md): Gemma und Qwen je 240 Calls erfasst; Gemma Feld 69,93% Referenz-F1, Qwen 62,36%; Objektkontext und Klassengruppen deutlich schwächer, fehlerhafte Feldzuordnung dominiert. Qwen zwei Trunkierungen. NuExtract3 vor Inferenz am nativen Render-Gate gescheitert; [R2 isolierte Reparatur](ENT_04A_NUEXTRACT_R2_REPAIR_2026-12-29.md) lokal getestet und Hostlauf abgeschlossen (240 Calls, 230 ok, 10 truncated; Feld-F1 57,92 %, Kontext/Klassengruppen deutlich schwächer). Kein Produktionsentscheid. Drei Eingabemethoden, zwingendes JSON-Schema und Quellenprüfung. [Gesamtstatus und unabhängiger Reviewauftrag](ENT_04A_STATUS_REVIEW_2026-12-29.md). [Gemini-Gesamtreview vom 29.12.](ENT_04A_GEMINI_GESAMTREVIEW_2026-12-29.md) in zwei Runden eingeholt und kritisch eingeordnet: schmaler Architekturvergleich A/B/C, unabhängige annotierte Stichprobe, keine weiteren Modellrunden ohne Lücke. [Aktualisierte externe Gemini-Zweitmeinung und kritische Synthese](ENT_04A_GEMINI_UPDATE_METHODIK_2026-12-29.md): Herstellervergleich GLiNER2/2.5 geprüft, gezielte Folgeoptimierungen (GL-Klassengruppen, DICT historische Aliasse, BERT native Grenzen, LLM-Ökonomie), danach COMP01/FUSE01/CASC01; DIST01 optional. Kennzahlen und Aufwandshypothesen nicht als Abnahmegates übernommen. Keine Freigabe; HeidelTime im Freitext sowie größere unabhängige
Qualitätsprüfung und produktive Einbindung offen. Alle Methoden gelten für
2.4a/b/c, diese unterscheiden die Informationsquellen, nicht die Methodik.
**Historischer Plan und Befund 30.12. (Abnahmereihenfolge inzwischen geändert):** [R2-/DICT03-Befund und nächste sechs Pakete](ENT_04A_NEXT_PLAN_2026-12-30.md): GL06, DICT03 (offline bereits ausgeführt), TIME01, COMP01, FUSE01, CASC01 (Gemma). Keine weiteren Modellrunden jetzt. Danach gemeinsames Review durch Gemini und Claude, Goldreferenz und erst nach Abnahme Vollauf. [Befund GL06/TIME01/COMP01/FUSE01 30.12.](ENT_04A_GL06_TIME01_COMP01_FUSE01_BEFUND_2026-12-30.md): alle Hetzner-Arme COMPLETE, COMP01/FUSE01 auf echten Ergebnissen ausgewertet. GLiNER2 Gruppen/Einzelklassen schlechter, klassenspezifische Schwellen in-sample vielversprechend; ungefilterte Union nicht tragfähig. CASC01 abgeschlossen: 80/80 logische Aufrufe; GL02 + Judge-Filter + Nachsuche explorativ 73,46% Exact-F1 auf TOP10-Proxy. Keine Architekturfreigabe daraus. GOLD100, unabhängiges Review, GOLD04 und BENCH100 vor Vollauf; [GOLD04/BENCH100-Vorbereitung](ENT_04A_GOLD04_BENCH100_PLAN_2026-12-30.md); [aktueller Stand](ENT_04A_CASC01_GOLD03_BEFUND_2026-12-30.md).

**Entscheid 31.12./01.01.:** keine menschliche Annotation und keine weitere umfangreiche Gold-/Benchmark-Runde als Voraussetzung für den Pilot-Vollauf. SILVER100 aus gespeicherten KI-Annotationen und DEV-Judges; 1.783 akzeptierte, 19 ambige Fundstellen. Keine neuen OpenRouter-Aufrufe für FULL01/R2. GL2 alle Labels, SBB als Kernsignal, kuratierte Straßen, selektive direkte Gemma-Extraktion (250 Felder) und konservative Fusion mit getrennten Kandidaten. Der simulierte CASC01-Filtergewinn ist nicht als echter GL2-only-Judge belegt. Der Vollauf 2.4a ist inzwischen einschließlich Gemma und Merge abgeschlossen. 2.4b Hetzner-Baseline, lokaler Qwen3.6-35B-A3B-Zweitpass (statt begonnener Gemma12B-Inferenz) und Merge inzwischen abgeschlossen. Kein unabhängiger BENCH100, keine produktive Freigabe und keine Datenbankänderungen. [Verbindlicher Arbeitsstand](ENT_STATUS_2027-01-02_FINAL.md).

**Entity Linking 02.01. – Pilot eingefroren:** LINK01–05 (OpenSearch, Reranking, Exact-Snapshot mittels Hashmap, Metadaten-Nachladen), LINK06/07 (konservativer Kontext-/Alias-Check und Feldtriage), STATUS01 (bestehende OpenSearch/PG-Infrastruktur verifiziert), LINK08 (Exact-first und historische Straßenaliasse, begrenztes Fuzzy, PG-Snapshot), LINK09 (100 lokale Diagnose-Judges) und 2.4b LINK01 abgeschlossen. Aho-Corasick dient der Freitext-Kandidatenerkennung im DICT02, nicht dem Nachschlagen bekannter Spans. Kein neuer SQLite-/LMDB-Dienst oder V2-Agentloop. LINK_FINAL01 konsolidiert Original-, KI-Caption-, Kontext- und Audit-Kanäle mit vollständiger Rohprovenienz. 200.807 Erwähnungsreferenzen, 112.757 gruppierte Oberflächen, 3.611 deduplizierte Vorschlagspaare, 81 kontextgestützt; 40.864 vorhandene GND-Keyword-Zeilen separat. Keine Propagation neuer LLM-IDs, keine fachliche Verifikation oder produktive Integration. Weitere Linking-Optimierung vorerst einstellen. [Details, Status und Artefakt-SHAs](ENT_STATUS_2027-01-02_FINAL.md).

#### 2.5 Neue Identifikationshypothesen gewinnen

Für bislang unbelegte Identifikationen drei Wege getrennt erproben und
Gegenbelege dokumentieren.

- **2.5a** Multimodale Auswertung und gezielte Recherche in weiteren Quellen.
- **2.5b** Spezialisierte Modelle für visuelle Datierung und Ortserkennung (Rang 3).
- **2.5c** Abgleich mit belegten Vergleichsobjekten der Sammlung einschließlich geometrisch geprüfter Bildbezüge aus Rang 1.

#### 2.6 Ereignisse, Rollen und Beziehungen verknüpfen

Die bestehende CIDOC-CRM-kompatible Ereignisstruktur erweitern. Schon bei
2.1–2.5 Beziehungen mit Quelle und Unsicherheit erfassen und zur Prüfung
zurückspielen. Bei einer Aufnahme in Berlin um 1860 können etwa Lebensdaten
und Wirkungsort eines Fotografen helfen, Namensgleiche auszuschließen.
Ein plausibler Kandidat bleibt bis zur Prüfung eine Hypothese.

[Ausführlicher Daten- und Methodenrahmen](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#rang-2-entitätserschließung-und-cidoc-crm-kompatible-ereignisse).

### Rang 3 – Visuelle Ortserkennung

Spezialisierte VFM-Erweiterung mit bereits lokalisierten historischen Bildern
und ggf. weiteren georeferenzierten Referenzen; Ortsidentifikation als
überprüfbare Hypothese. Synergien mit Rang 2, Use Cases 2.5b/2.5c.

### Rang 4 – Objektzählung

CountGD gegen deduplizierte SAM-Instanzen prüfen (Personen, Fahrzeuge, weitere
Motive; Fehler bei Überdeckung und kleinen Details).

### Rang 5 – Kleidungsanalyse

Explorativer Test historischer Kleidung und Attribute mit spezialisierten
Modellen; Eignung für historische Medien und Trainingsdomänen prüfen.

### Rang 6 – Provenienzkette und Objektbiografien

Besitz- und Eigentumswechsel, Erwerb, Transfer und weitere Stationen aus vorhandenen
Quellen extrahieren, chronologisch und objektübergreifend verknüpfen. Quellenbelege,
Rollen, Unsicherheit und Lücken explizit erhalten; keine unbelegte Besitzbehauptung.

### Rang 7 – Zeitzeugenaussagen mit Sammlungsobjekten verknüpfen

Vorhandene passende Aussagen finden und Objekt mit konkreter Quellenpassage bzw.
Audio-/Video-Zeitmarke verbinden; thematische Nähe von belegtem Objektbezug trennen.

### Rang 8 – Vollständigkeitsprüfung (Python / OpenRefine)

Feldabdeckung, Pflicht-/Kontextfelder, leere Listen und Platzhalter, Dubletten und
formale Konsistenz auf Datensatz- und Sammlungsebene messen. Sammlungsbezogene
Regeln und prüfbare Befunde, keine automatischen Quelldatenänderungen.

**OBJ_KI_AUDIT01 (01.01.):** alle 1.898 Pilotobjekte technisch profiliert. Keine gemeinsame breite Lücke in den bestehenden Hauptstufen erkennbar. Je 186 unterschiedliche Objekte ohne Farbnamen bzw. Schlagwort-Modellmetadaten, zwei Machine-Heart-Läufe ohne Lesart oder Nicht-Lesart-Begründung, eine PAD-Zeilendifferenz. Fünf fehlende Fließtextvektoren haben keine entsprechende Texteingabe. Gezielte Nacharbeit statt pauschaler Reruns; noch nicht ausgeführt. [Befund und Dimensionen](ENT_04B_QUELLEN_AUDIT_2027-01-01.md#4-obj_ki_audit01-haben-alle-objekte-ihre-ki-läufe-durchlaufen).

### Rang 9 – Logische und semantische Prüfung (LLM)

Datensätze und Sammlungszusammenhänge auf Widersprüche, unplausible Angaben,
Rollen-/Ereigniskonflikte und Inkonsistenzen prüfen. Belege, Unsicherheit und
Review-Status speichern; LLM-Befund ist kein gesicherter Fehlernachweis.

**OBJ_QA01–10 (02.01.):** Python-Screening A (Original, 330 Flags), B (A+KI, 686 zusätzliche Flags); C (externe Quellen) nicht verfügbar und pausiert. Drei lokale LLM-Dimensionen am selben TOP10 abgeschlossen: temporal, geografisch, Person/Rolle. Qwen3.6-35B-A3B derzeit Standard, Qwen4 Vergleich, Gemma26B Reserve, Muse Glimmer für komplexes Reasoning; Qwen9B/Gemma12B für gleichartige Routinetests pausieren. Keine modellübergreifende Goldgenauigkeit nachgewiesen, keine Korrekturen. A/B/C getrennt. [Modellbefunde und Laufzeiten](ENT_STATUS_2027-01-02.md).

**OBJ_QA11–16 (02.01.): Start auf Netcup gemeldet, Live-Status nicht geprüft.** Material/Technik, Maße/Mengen, Objektart/Funktion/Motiv, Provenienz/Erwerbung, Ereignis/Institution, Inschrift/Identifikator. Dieselben zehn Objekte auf A; Qwen3.6 und Qwen4 alle sechs, Muse nur Provenienz und Ereignisse, Gemma26B optional. 140 lokale Aufrufe geplant; 12 lokale Tests bestanden, keine realen QA11–16-Ergebnisse übermittelt. Drei externe Blindvergleiche je Dimension als ergänzende Vergleichsstimmen, kein Gold; keine Web-/Toolrecherche im vorgesehenen Vergleich. [Methodenvertrag und Systemprompts](OBJ_QA11_16_METHOD_2027-01-02.md). Nach Abschluss auswerten, keine ungeprüfte Vollskalierung.

### Rang 10 – Gegenwartsbezug

Historische Sammlungsobjekte mit heutigen Fragen, Debatten und Entwicklungen
in nachvollziehbarer Weise verbinden. Historische Evidenz und gegenwärtige
Interpretation trennen; Bezüge nicht aus bloßer Ähnlichkeit behaupten.

### Rang 11 – Lebenswelt und Alltag

Objekte über historische Lebenswelten, Alltagspraktiken und menschliche
Erfahrungszusammenhänge erschließen. Quellenbasierte Kontextualisierung,
dargestellte Praxis und Interpretation unterscheiden.

### Rang 12 – Knowledge Graph / GraphRAG

Getrennte Projektion mit Herkunftsnachweisen von
expliziten Daten und KI-Anreicherungen als zusätzlicher Retrieval-Pfad;
graphgestützte Suche und agentische Orchestrierung gesondert evaluieren.
Die Referenzinstallation arbeitet mit einer separaten CIDOC-CRM-orientierten
Graphprojektion. Sie ist kein Bestandteil des öffentlichen Core-Workflows.

### Rang 13 – ColBERT / Late Interaction

Zusätzlicher Versuch für Textquellen und
feinere Passage-Repräsentationen, ggf. BGE-M3-Mehrvektoren als Baseline.
Kein aktueller Produktionspfad. Nicht mit visueller Dokumentvektorisierung
verwechseln.

Ränge 6–9 in der Reihenfolge der besprochenen Ergänzungen eingeordnet; 10 und 11
explizit benannt. Für neue, noch nicht ausdrücklich beauftragte Versuche in Rängen 6–11 keine Modell- oder Compute-Freigabe; Rang 8 Audit und Rang 9 QA01–16 sind dokumentierte Einzelaufträge, keine Folgefreigabe.

Weitere Vorschläge sind dokumentiert, aber zurückgestellt:
[Recherche-Backlog](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#zurückgestellt-keine-neue-eigenständige-pilotpriorität).

### Rang 14 – Sammlung Online · 78 Gesprächspunkte in sechs Clustern

Stand 01.01.2027. Die Liste bündelt die Entscheidungen und offenen Fragen aus
der internationalen Museumsrecherche. Die Kennungen **1.1–1.17**, **2.1–2.10**
und **3.1–3.51** beziehen sich auf die drei Gesprächslisten. Verweise wie
„2.4c“ im Text beziehen sich auf die technische Roadmap.

Jeder Punkt steht einmal im thematisch passenden Cluster. K1 bis K6 im
Eintrag benennen weitere Zuständigkeiten. Die Reihenfolge ist keine zusätzliche
Priorisierung. Bestehende Funktionen, Prüfideen und geplante Arbeiten sind
gemeinsam erfasst. Der Eintrag erteilt keine Modell- oder Compute-Freigabe.

#### K1 – Frontend, UX, Zielgruppen und Evaluation

- **1.5** Spartenspezifische Fachfelder je Objektart passend präsentieren. Geringe Priorität.
- **1.6** Bestandteile und Zubehör am Objekt zeigen. Geringe Priorität.
- **1.13** Technische Metadaten der Digitalisate anzeigen. Derzeit zurückgestellt, hier nur zur Übersicht geführt.
- **1.15** Kuratierte Einstiege wie Neuerwerbungen anbieten.
- **1.16** Ausstellungsort und aktuelle Zugänglichkeit eines Objekts zeigen.
- **1.17** Objekte vergleichen, merken und zu eigenen Zusammenstellungen bündeln.
- **2.4** Treffergründe mit passenden Textstellen oder Bildhinweisen erklären. K5 liefert die Treffergründe.
- **2.6** Alternative Ergebnisansichten wie Liste, Tabelle, Karte, Zeitachse und visuelle Gruppen anbieten.
- **2.7** Informationstiefe, Erklärungen und Sucheinstiege an den tatsächlichen Bedürfnissen der Nutzergruppen ausrichten.
- **2.8** Nachnutzung gemeinsam planen, einschließlich Rechte, Downloads, Zitation, persistenter Links, Ergebnisexport, API und offener Daten.
- **2.10** Fehler melden, Wissen ergänzen und weitere Beteiligungsformen zielgruppengerecht gestalten.
- **3.2** Portalseiten für Personen, Orte und Ereignisse nach dem Vorbild der acht Themenschwerpunkte prüfen.
- **3.3** Barrierefreiheit für Suche, Filter, Medien und Objekttexte berücksichtigen, einschließlich Tastatur, Screenreader und Alternativtexten.
- **3.4** Mehrere Medienansichten, Zoom und Navigation auf dem vorhandenen IIIF-Angebot aufbauen.
- **3.6** Mehrsprachigkeit der Oberfläche und der Objektinformationen getrennt planen.
- **3.13** Einstieg ohne Suchbegriff, direktes Stöbern mit Filtern und Beispielanfragen ermöglichen.
- **3.14** Umfang und Zusammensetzung des Onlinebestands über die vorhandenen Statistiken vermitteln.
- **3.15** Rollen über typisierte Beziehungen in der geplanten Neo4j-Graphansicht und gegebenenfalls auf Personenseiten zeigen. Rollensuche siehe 3.19.
- **3.25** Eigene Bilder als Suchvorlage hochladen. Zuerst Bedarf durch Zielgruppenanalyse klären, bei Bedarf in K5 umsetzen.
- **3.27** Dynamische Facetten je Sammlung oder Objektart prüfen. Nutzen offen.
- **3.28** UND und ODER bei der Filterauswahl verständlich anbieten. K5 setzt die Verknüpfung um.
- **3.29** Trefferzahlen je Filterwert, aktive Filter, einzelne Entfernung und vollständiges Zurücksetzen gestalten.
- **3.30** Einbeziehung und Darstellung bildloser Objekte in Trefferliste und Detailseite klären.
- **3.31** Für geeignete Merkmale die Auswahl „mit“, „ohne“ und „beliebig“ anbieten, etwa für Transkriptionen oder Katalogtexte.
- **3.32** Dieselbe Auswahl auf Audio, Video, 3D, mehrseitige und zoombare Digitalisate anwenden. Gemeinsam mit 3.31 behandeln.
- **3.33** „Neu online“ und „zuletzt aktualisiert“ vom Erwerbungsdatum unterscheiden.
- **3.34** Projekte und Sonderbestände als sammlungsübergreifende Filter prüfen.
- **3.36** Felder, Statussymbole, Bildbeschnitt und Schnellansicht der Trefferkarten festlegen.
- **3.39** Suchzustand teilen und bei Rückkehr aus der Detailansicht einschließlich Scrollposition wiederherstellen.
- **3.40** Feldwerte mit Suche, Entitätsseiten und externen Normdaten verlinken.
- **3.45** KI-Herkunft nachvollziehbar und zurückhaltend zeigen. Technische Details aus PostgreSQL bei Bedarf zugänglich machen.
- **3.50** Einbindung in die Museumswebsite, Navigation und Zugang ohne Konto gestalten.
- **3.51** Erfolg je Zielgruppe anhand konkreter Suchaufgaben, Trefferqualität, Antwortzeit und Verständlichkeit evaluieren.

#### K2 – Datenexport und Mapping

- **1.1** Werkfamilien, Serien, Vorlagen und Varianten im Originalbestand prüfen. Optional in K4 geometrische und visuelle Ähnlichkeit für Beziehungsvorschläge nutzen (Rang 1).
- **1.2** Signaturen, Marken, Stempel und Aufkleber zuerst im Export prüfen. Später gegebenenfalls ein spezialisiertes Erkennungsmodell in K4 erproben.
- **1.4** Stile, Epochen und kulturelle Zuordnungen mappen. Danach K4 analog zu den Themenschwerpunkten erproben. Relativ hohe Priorität.
- **1.7** Maße, Gewicht, Format, Volumen, Messbezüge und Einheiten prüfen und mit K4 normalisieren. Hohe Priorität.
- **1.9** Ausstellungen, Rezeption, Literatur und Forschung aus vorhandenen Feldern erschließen. K4 ergänzt belegte Passagen aus 2.4c.
- **1.12** Sichtbaren Text auf Objektdigitalisaten prüfen. Vorhandene Transkriptionen erfassen, dann in K4 OCR einschließlich Spracherkennung untersuchen. Siehe 3.44.
- **2.1** Alternative Benennungen, historische Titel, regionale und mehrsprachige Varianten erheben. Mit K3 fachlich einordnen.
- **3.1** Zwei- bis dreistufiges Findbuch mit sammlungsspezifischen Bestandsgruppen abbilden. Ober- und Unterbegriffe der GND separat prüfen.
- **3.21** Georeferenzierung von Ortsangaben und Koordinaten prüfen. K4 ergänzt Ortsvorschläge, K5 ermöglicht Umkreis- und Gebietssuche (2.3 und Rang 3).
- **3.35** Hierarchische Objektbeziehungen wie Mappe und Einzelblatt prüfen. K5 gruppiert und zählt, K1 gestaltet die aufklappbare Darstellung.

#### K3 – Kuratorische und fachliche Entscheidungen

- **1.10** Zustand, Authentizität und Konservierung fachlich beurteilen. Keine automatische KI-Bewertung vorgesehen.
- **1.14** Erschließungs- und Forschungsstand fachlich einordnen. Geringe Priorität.
- **3.48** Kriterien für sensible Objekte und Inhalte festlegen. K1 greift die bereits besprochenen Hinweise, Disclaimer und Einwilligungen auf.

#### K4 – KI-Anreicherung und Datenqualität

- **1.3** Form, Dekoration und Ornamentik experimentell mit Bildanalyse erschließen. Bedarf offen.
- **1.11** Berliner Ereignisse als Pilot mit mittlerer Priorität testen. Ereigniskatalog vorgeben oder aus den Pilotdaten ableiten. Überschneidungen mit der Website prüfen.
- **2.3** Schlagworte aus Phase 1 gezielt auf „dargestellt“, „erwähnt“ und „Eigenschaft des Objekts“ prüfen. Erst danach über Nacharbeit entscheiden. NER und Graph separat betrachten.
- **2.9** Informationsquellen je Aussage klassifizieren, etwa Museum, Publikation, Normdaten und KI-Synthese. Relativ hohe Priorität.
- **3.5** Widersprüche und Lücken innerhalb eines Datensatzes und über Bestandsgruppen hinweg prüfen (Ränge 8 und 9). In K1 klären, wann die öffentliche Darstellung von Unsicherheit hilft.
- **3.42** Quellenbasierte Objektbiografie zu Nutzung, Alltag und Gegenwartsbezug erproben (Ränge 10 und 11). Darstellung in K1, Eigentumsgeschichte in K6.
- **3.43** Zeitzeugenaussagen bis zur Passage oder Zeitmarke verknüpfen (Rang 7). Direkten Objektbezug und thematische Nähe auch in K1 unterscheiden.
- **3.44** OCR mit Seiten- und Positionsdaten speichern. K5 liefert Fundstellen, K1 hebt sie im IIIF-Viewer hervor.
- **3.46** KI-Metadaten nach Herkunft, Konfidenz und Prüfstatus klassifizieren. In K5 die Wirkung auf Suche und Ranking steuerbar machen. In K1 eine getrennte Wahl des KI-Anteils für Suche und Anzeige prüfen.

#### K5 – Hybride Suche und Retrieval

Alle CIDOC-CRM-basierten Suchfunktionen gehören in K5. Die Darstellung der Beziehungen gehört in K1.

- **2.2** Historische und diskriminierende Begriffe über heutige Entsprechungen auffindbar machen. Bereits angedacht, Umsetzung und Darstellung mit K1 abstimmen.
- **2.5** Autovervollständigung, Tippfehlertoleranz und Vorschläge bei leeren Ergebnissen umsetzen.
- **3.7** Expertensuche mit kombinierbaren Feldern und Operatoren ermöglichen.
- **3.8** Wortlaut, Phrasen, Platzhalter und Ausschlüsse unterstützen und Suchsyntax erklären.
- **3.9** Inventarnummern einschließlich alter Nummern und Schreibvarianten erkennen. Eindeutige Treffer direkt öffnen.
- **3.10** Automatische hybride Suche und wählbare wörtliche oder semantische Suche gegeneinander prüfen.
- **3.11** Suchumfang für Objektdaten, Begleittexte, Publikationen und Website-Inhalte festlegen.
- **3.12** Personen, Orte, Institutionen und Ereignisse als eigenständige Treffer anbieten.
- **3.16** Über verknüpfte biografische Merkmale wie Beruf, Lebenszeit und Wirkungsort recherchieren.
- **3.17** Herstellungs-, Aufnahme-, Darstellungs-, Veröffentlichungs- und Erwerbungszeit getrennt durchsuchen.
- **3.18** Suchlogik für ungefähre Datierungen und überlappende Zeitintervalle definieren.
- **3.19** Rollenbasierte Entitätensuche über Ereignisse und Beziehungen umsetzen, etwa „von Zille“, „zeigt Zille“ oder „erwähnt Zille“ sowie Herstellungs-, Nutzungs- und Darstellungsorte (2.6 und Rang 12).
- **3.20** Vorhandenes Berliner Straßenverzeichnis mit historischen Namen in die Suche einbinden. Gleichnamige Straßen und zeitliche Zuordnung berücksichtigen.
- **3.22** Werkstoffe, Bildträger und Herstellungsverfahren getrennt recherchierbar machen.
- **3.23** Objektart und dargestelltes Motiv unterscheiden, etwa einen Stuhl und eine Fotografie eines Stuhls.
- **3.24** Bestehende Farbsuche um Kombinationen mehrerer Farben und gegebenenfalls deren Anteile erweitern. Bedarf für Farbpalettensuche prüfen.
- **3.26** Gleiche Aufnahme, ähnliches Motiv und ähnliche Komposition unterscheiden (Rang 1). Auswahl und Erklärung mit K1 gestalten.
- **3.37** Standardsortierung und Relevanzgewichtung bestimmen. K1 bietet die Auswahl und erklärt die Reihenfolge.
- **3.38** Vollständige Filterergebnisse und begrenzte Ähnlichkeitstreffer auseinanderhalten. K1 kennzeichnet exakte und geschätzte Trefferzahlen.
- **3.47** Abdeckung als Kriterium für die Bereitstellung neuer Filter festlegen. „Noch nicht untersucht“ und „Merkmal fehlt“ unterscheiden.

#### K6 – Provenienz, Eigentumsverhältnisse und Objektstatus

Dieser Bereich bündelt Datenprüfung, fachliche Bewertung, KI-Unterstützung, Recherche und Veröffentlichung. Anschluss an Rang 6.

- **1.8** Erwerbungsart, Erwerbungsjahr, Schenkende, Sammler und Vorbesitz zuerst in den Quellen prüfen, danach KI-gestützt erschließen. Höchste Priorität.
- **3.41** Provenienzketten mit Besitz-, Eigentumswechseln und Leihstationen chronologisch und objektübergreifend recherchierbar machen. Belege, Lücken, ungeklärte Verhältnisse und Restitutionsfragen sichtbar auseinanderhalten.
- **3.49** Vermisste, gestohlene, geraubte und besonders geschützte Objekte fachlich unterscheiden. Kennzeichnung, Recherche und öffentliche Freigabe je Status klären.
