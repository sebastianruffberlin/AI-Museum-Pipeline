# ENT_04A – konsolidierter Status und Entscheidungsreview, 29.12.2026

> **Historisches Dokument.** Die Folgepakete sind inzwischen abgeschlossen, SILVER100 ist aufgebaut und die ersten lokalen Volläufe laufen. Für Anschlussarbeiten gilt der [konsolidierte Arbeitsstand 01.01.2027](ENT_STATUS_2027-01-01.md); keine neue TOP10-Modellrunde oder menschliche Goldabnahme aus diesem alten Plan ableiten.

**Aktualisierung 30.12.2026:** [CASC01-Gesamtbefund, GOLD100 und GOLD03-Brückenpilot](ENT_04A_CASC01_GOLD03_BEFUND_2026-12-30.md). CASC01 abgeschlossen; die neue Referenzstichprobe ist ausgewählt, der API-Brückenpilot 3/3 PASS. Vollständige Annotation, menschliche Prüfung und unabhängige Bewertung stehen aus. Die folgenden älteren Statusangaben bleiben historisch erhalten.


**Fortschreibung 30.12.2026 (Ergebnisarchiv DICT02):** [Voll-GND-Befund](ENT_04A_DICT02_BEFUND_2026-12-30.md): alle vier Indizes COMPLETE, 8.680.601 Dokumente, 4.138 typisierte Kandidaten-Fundstellen (2.395 ohne Sachbegriffe), 1.083 Indexschlüssel nachgeschlagen, maximal 367,3 MiB Python-RSS. Referenzvergleich auf 315 groben PER/ORG/LOC-Spans: 176 exakt gegenüber 91 in den drei entsprechenden DICT01-Armen, aber nur 7,35 % Referenzpräzision. Breite GL/BERT/LLM-Field-Union gewinnt durch DICT02 sieben zusätzliche Referenzspans; naive Union ist kein Produktivverfahren. Mehrwort-/Typ-/Kontextfilter sowie direkte ID-Previews als gezielte Optimierung, kein weiterer Vollscan nötig für Post-hoc-Filter. Keine menschliche Goldvalidierung oder Identitätsentscheidung. Sachbegriffe getrennt. NuExtract-Status unverändert ohne neues Ergebnisarchiv. 


**Fortschreibung 30.12.2026 (Hostlog des Nutzers):** [DICT02 Laufprotokoll](ENT_04A_DICT02_PLAN_2026-12-29.md#laufprotokoll--fortschreibung-30122026) – Original-AIO nach Downloadproblem byteidentisch aus separatem Delivery-Branch auf Hetzner wiederhergestellt, 5/5 Hosttests und TOP10-Hash-Gate bestanden, vollständiger Personenexport begonnen (200.000/6.565.292). Dieser Bericht ist der historische Startzustand; der anschließende Ergebnisbefund steht unten. Nutzer meldet auch, dass NuExtract läuft; ohne aktuellen Log keine Bestätigung der Modell-/Rundenidentität oder Qualität. Keine Änderungen der bisherigen Vergleichswerte oder Produktionsentscheidung.


**Fortschreibung 29.12. nach Ergebnisarchiv:** [LLM01 R1 Befund](ENT_04A_LLM01_BEFUND_2026-12-29.md): Gemma/Qwen je 240 Calls erfasst; Einzelfeld klar vor Kontext/Klassengruppen; NuExtract ohne Qualitätsresultat, [R2 Reparatur](ENT_04A_NUEXTRACT_R2_REPAIR_2026-12-29.md) lokal getestet, Hostlauf offen. [DICT02 Voll-GND](ENT_04A_DICT02_PLAN_2026-12-29.md) separat aufgebaut. Die folgenden ursprünglichen Reviewangaben bleiben als historischer Stand erhalten.


**Roadmap 2.4a, Entwicklungsphase.** Stand: letzte übermittelte Netcup-Logs vom 29.12., nicht live auf dem Host verifiziert. Drei Methodenfamilien technisch exploriert, vierte gestartet. Keine unabhängige Qualitätsvalidierung, keine produktive Freigabe, keine Änderungen an Sammlungsdaten. Dieses Dokument aktualisiert den [Gemini-Review vom 28.12.](ENT_04A_NER_METHODENREVIEW_GEMINI_2026-12-28.md), ersetzt aber nicht die Einzelbefunde.

## 1. Ziel und Datengrundlage
Stadtmuseum Berlin: ca. 4,6 Mio. Objekte, 40 Teilsammlungen, rund 300.000 digitale Datensätze, rund 100.000 online. NER soll belegte Erwähnungen für Suche, Facetten, Kontextualisierung und spätere Beziehungen liefern. 2.4a ausschließlich Original-Museumsmetadaten, 2.4b zusätzlich KI-Felder/Zwischenfassungen, 2.4c verknüpfte Textquellen/RAG. Dieselben vier methodischen Wege; Quellen bleiben getrennt. Entity Linking, Identitätsauflösung, Normierung, Rollen/Relationen und implizite Wissensgewinnung sind nicht Teil dieses Benchmarks. 2.1/2.3 warten auf Originalexport mit GND-/GeoNames-IDs. 2.2 strukturierte Datierungen separat: Python löst 692/692 nichtleere unterschiedliche Rohwertpositionen syntaktisch; HeidelTime kein Mehrertrag dort, im Freitext noch nicht untersucht.

ENT_00: 1.898 Objekte, 1.898 eindeutige Inventarnummern. 166 Beschreibungen (8,75 %) ausdrücklich gekürzt; Ursache nicht belegt; vier TOP10-Beschreibungen betroffen. 19 ausgewählte museale Inhaltsfelder, 1.818.686 Zeichen im Kerntextbestand laut Vorbereitung. TOP10 = bewusst zehn metadata-reichste Entwicklungsobjekte, keine repräsentative Stichprobe, SHA256 9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add. 525 typisierte Referenzspans (461 Haupt, 57 nested, 7 Marken), LLM-Vorannotation, menschlich ungeprüft; Referenz-SHA 46031872fabd52a8c5fd97fcfe52844d29949e64da773cb555231f5705097690. 50 weitere Objekte reproduzierbar gezogen, noch nicht als unabhängiges Gold etabliert; Überschneidung mit TOP10, Verteilung und Klassen-Support vor Nutzung prüfen. Rohtexte/Referenz/Ergebnisarchive bleiben privat.

13 Klassen: PERSON, ORGANISATION, UNTERNEHMEN, ORT, STRASSE_PLATZ, ADRESSE, BAUWERK, EREIGNIS, VERANSTALTUNG, ZEIT, WERK, PRODUKT, MARKE. Nur explizite benannte Entitäten; Produktgattungen keine benannten Produkte, Marken nicht mit beliebigen Firmen gleichsetzen. Nested und fachlich begründete Mehrfachlabels zulassen. Strukturfelder sind Hinweise, keine Wahrheit; Wiederholung bekannter Angaben von zusätzlichem Erkenntnisgewinn in Beschreibung/Kontext trennen.

## 2. Methoden und Ergebnisstand

| Pfad | Lauf | Status | Arbeitsbefund |
|---|---|---|---|
| 1 Katalog/Regel | DICT01 R1/R2 | 5 Scopes, 15 Arme vollständig | Kuratierte Straßen/Namen sinnvoll; ungefilterte Aliasse fehleranfällig |
| 2 Fest trainierte Tagger | BERT01 | 4 Modelle, 5 Arme vollständig | Flair/SBB Kernklassen, Historic Grenzproblem, INT8 kein Vorteil |
| 3 Zero-shot Encoder | GL01–05 inkl. GL25 | 7 Checkpoints vollständig | GLiNER2 breite Baseline; Multi21 Vergleich; Bauwerk-Spezialsignal |
| 4 Generativ | LLM01 | gestartet, partiell | NuExtract3 Render-Gate fehlgeschlagen; Gemma Schema/Smoke erfolgreich und erste Calls; Qwen ausstehend im letzten Log |
| Zeit ergänzend | HeidelTime Freitext | offen | Spezialvergleich gegen Python/NER, getrennt von 2.2 |

### Ansatz 3: GLiNER
[GL01](ENT_04A_GL01_2026-12-28.md), [GL05 Gesamtbefund](ENT_04A_GL05_BEFUND_2026-12-28.md). GL01/02 sind derselbe GLiNER2-Checkpoint mit anderen Varianten. Feldmodus 190 Inputs, Kontext 10 Objektinputs; Wortfenster 64/128/256 mit Überlappung, deutsche/englische Labels, spezifische Labels und Beschreibungen soweit nativ unterstützt, Score-Floor .3 plus post-hoc Schwellen .3–.9. Kein vollständig faktorielles Design: Varianten zwischen Modellen teilweise asymmetrisch; gemeinsamer Arm und best-of separat. GL01 Feld 835 vs Kontext 872 Treffer, 110,47 vs 59,97 s; Referenz-F1 59,7 vs 59,4%.  

| Checkpoint | bester TOP10-Vollschema-F1 (%) |
|---|---:|
| fastino/gliner2-multi-v1 | 68,91 |
| urchade/gliner_multi-v2.1 | 63,31 |
| knowledgator/gliner-relex-multi-v1.0 | 59,57 |
| fastino/gliner2.5-multi-v1 | 57,41 |
| VAGOsolutions/SauerkrautLM-GLiNEREL-314m | 57,02 |
| VAGOsolutions/SauerkrautLM-GLiNER | 47,33 |
| numind/NuNER_Zero | 44,09 |

Explorative best-of-Schwellen (optimistisch); nicht unabhängige Accuracy und kein SOTA-Ranking. GL05 bei Bauwerk 36/42 Referenzmatches bei 50 Vorschlägen vs GL2 23/42 bei 40. Reines GL05 insgesamt schwach, spezifischer Gewinn prüfenswert. GL2+GL05 Union 410/525 Matches bei 825 Kandidaten, F1 60,74 statt 68,91. GL2+Multi21+NuNER+GL05 Union 433/525 (82,48% Referenzrecall), F1 54,16; ausdrücklich nicht alle sieben Modelle. Zeit/Person/Ort deutlich besser als Produkt/Marke/Ereignis/Werk; seltene Klassen unsicher. GL04 Offline-Basisencoder-Tokenizer und protobuf nachgezogen, technisch abgeschlossen. GL05 Gewichte sicher konvertiert. Kein weiterer Modellzoo ohne konkrete Lücke.

### Ansatz 2: klassisches NER
[BERT01 Befund](ENT_04A_BERT01_BEFUND_2026-12-28.md). Klassische Modelle können nicht alle 13 Klassen nativ liefern. Fairer gemeinsamer Kern PER/LOC/ORG (ORG inkl. Unternehmen, LOC eng nur Ort vs breit auch Straße/Adresse/Bauwerk); AjMC nur PER/LOC, Werk/Zeit separat. MISC/SCOPE nicht in erfundene Klassen umdeuten. Native Feldarmwerte, breite Kernklassen gegen Vorannotation (315 Spans):
| Arm | enger F1 | breiter F1 | breit relaxed F1 | Feld s | Gesamt s | Peak RSS GiB |
|---|---:|---:|---:|---:|---:|---:|
| Historic FP32 |40,9|44,0|76,3|90,4|235,1|1,86|
| Historic INT8 |40,9|44,0|76,3|200,7|385,2|2,84|
| Flair German Large |63,8|75,0|82,7|409,3|1252,9|6,94|
| SBB |64,5|71,7|76,2|129,8|309,8|1,73|

GL2 bester explorativer Kernarm 75,3% breit, nicht signifikant besser als Flair 75,0. Native Decoder/Windowing verschieden. Historic FP32 Randzeichen-Heuristik diagnostisch 63,6 statt 44,0; kein freigegebener Fix, Autoren-Decoder separat prüfen. INT8 auf diesem CPU-Pfad 1,64x Zeit und 1,52x RSS. AjMC keine DATE-Treffer, 20 WORK im Feld davon 0 exact; PER/LOC breit 27,2 exact/36,3 relaxed, kein allgemeiner Zusatzkandidat. Gegen GL02 en_labels Feld ergänzen Flair und SBB je 14 neue Referenzmatches; unselektierte Union senkt F1. SBB originaler Checkpoint mittels Gewichtshash und passendem Vokabular verifiziert. Reparaturen: Flair label_dictionary, tokenbasiertes Originalalignment, ORT 1.32 statt 1.22 für Q8, SBB native Python/Torch-Abhängigkeiten, Vokabular, Tokenizer. Alle COMPLETE; endgültigen reparierten Hostcode und Runtime noch sichern, ursprüngliches AIO allein reproduziert Endstand nicht.

### Ansatz 1: DICT01
[DICT01 Befund](ENT_04A_DICT01_BEFUND_2026-12-28.md). Aho-Corasick, Literal/Hauptname-normalisiert/Aliasse, Unicode-Wortgrenzen und Rückmapping; keine Identitätsentscheidung.
| Scope | Umfang | literal / norm / Alias | Alias mehrdeutig |
|---|---:|---|---:|
| Lokal (1888 Nicht-TOP10-Objekte) |2700 Feldwerte|70 / 73 / 78|n/a|
| Berliner Straßen |15.862|26 / 26 / 28|14|
| GND-Personen Berlin/info |63.263|1 / 1 / 9|1|
| GND-Organisationen Berlin/location |42.317|13 / 14 / 33|12|
| GND-Orte |334.696|101 / 104 / 158|51|

735 Rohzeilen aller Arme korrekt auf Originaltextspan ausgerichtet; Aliasunion 246 typisierte Spans. Max. 7,32 s pro Scope/Modus (inkl. Automat), RSS 1,19 GiB. Keine Genauigkeitsmetrik aus Modellübereinstimmung. GND-Personen place_of_activity/birth/death exist trotz Mapping =0; R2 info Berlin ODER Berliner, selektiv und lückenhaft. Lokale Akteure unklar, nicht blind PER. Straßen gute Präzisionshypothese, historische Aliasse (fruehere_namen) bislang nicht getestet. Einwort-/Kurzaliasse und Homonyme (Mark, Marken, Markt, Personennamen als Orte) erzeugen erhebliche FP. Nicht global ungefiltert einsetzen; kuratierter Kandidatenpfad, Aliastyp/Frequenz/Mehrdeutigkeit und Kontext prüfen; fuzzy nur vorgefiltert. OpenSearch vorhandene Indizes: Personen 6.565.292, Organisationen 1.573.108, Orte 334.696, Sachbegriffe 207.505; Straßenindex ca. 16.720 vor Snapshot. Index-Mapping allein belegt keine Datenqualität. Direkter ID-Kandidat ist nicht verifizierte Identität.

### Ansatz 4: LLM01 – Iststand
[LLM01 Plan](ENT_04A_LLM01_PLAN_2026-12-29.md). NuExtract3 4B Q4_K_M (Spezialextraktor), Gemma 4 12B IT Q4_0, Qwen3.5 9B Q4_K_M. Gleiche TOP10, 13 deutsche Klassendefinitionen; 190 Einzelfelder + 10 Objektkontexte + 40 Klassen-Gruppen (Akteure, Geografie, Zeit/Ereignisse, Werke/Produkte/Marken) = 240 Calls je Modell, 720 geplant. Kein Few-shot, keine fremden Vorschläge. Temperature 0, Seed 42, Reasoning off beabsichtigt, native Templates; /completion mit zwingendem JSON-Schema und unabhängiger Schema-Probe. Schema begrenzt Klassen, Felder, Pflichtschlüssel; Formatgarantie ist keine Semantikgarantie. Wörtliche evidence/text und Feld, Python-Alignment; mehrfach vorkommende Strings nur eindeutig mit Evidence auflösen, sonst ambiguous_occurrence. Trunkierung, unzulässige Felder, nicht wörtliche Strings, Duplikate separat. Rohantworten und atomare Call-Checkpoints. 11 lokale Tests bestanden, Host-Kompatibilität nicht vorab garantiert.

Anfangsfehler: kein llama-server auf Host-PATH; vorhandener laufender llama-swap-CPU-Container enthält /app/llama-server. Wrapper startet separaten Benchmark-Container aus vorhandener Image-ID, kein Pull/Upgrade, kein Eingriff in produktiven Container; Gewichtsordner read-only, Host-Netz mit temporärem Loopback-Port, 12 CPU-Kerne, 24 GiB Container-RAM-Limit. Netcup 16-Core EPYC/62 GB, gemeinsame Inferenzsperre, 12 Threads, Kontext 12288/1 Slot, 900 s pro Call, 6 h pro Modell. Kein paralleles zusätzliches Modell oder Training ohne Ressourcenprüfung.
Letzte vom Nutzer übermittelte Meldungen:
- INCOMPLETE nuextract3 RuntimeError('Native NuExtract template/instructions not rendered'). Gewicht heruntergeladen; Guard vor Inferenz verhindert methodisch falschen Lauf. Kein Qualitätsresultat, kein Beleg für Modellschwäche. Ursache: erwartete native Template-/Instruction-Marker fehlen im Renderpfad; genaue Ursache (API kwargs/Template/Runtime) weiter zu prüfen.
- SCHEMA_ENFORCED gemma4_12b; SMOKE gemma4_12b 3. Erste vier Field-Calls OK, 0/2/0/1 registrierte Treffer; 15,8 / 29,1 / 19,2 / 24,4 s. Nur Schema-/Smoke und Anfangsfortschritt belegt, nicht Abschluss. Qwen noch kein Status im vorgelegten Log.
- Keine aktive Änderung des R1-Quellcodes vorgesehen; NuExtract in separatem R2 mit gleicher Eingabe und nativer offizieller Template-Renderung, erneut Schema-/Semantik-Smoke und unveränderter Alignment-/Metriklogik. Ggf. direkte Renderung der offiziellen Jinja-Vorlage verifizieren. Änderung der Provenienz/Hashes dokumentieren, vorhandene Gewichte wiederverwenden, erst nach aktuellem Lauf über Lock/review starten. Noch nicht gebaut/gestartet. Gemma/Qwen nicht wegen dieses Fehlers abbrechen.
- AIO SHA cd6205ba7f401499793d94111214708ae441d64af5b58edb0c2718d9e9e22cec. Laufverzeichnis ent_04a_llm01_01, Log LLM01.log; endgültiges Ergebnisarchiv noch nicht erhalten. Extrapolation aus vier Calls unzuverlässig; alle 240 Calls pro Modell und Quoten/Ressourcen später messen. Endcode inkl. Wrapper, Image-Digest, Binary-Version, GGUF-Revision, Tokenbudget und Templatehash archivieren.

## 3. Messdesign und methodisch offene Punkte
Alle Verfahren auf Feld/Unicode-Offset/Typ/Dedup-Schema harmonisieren. Strict exact plus typgleicher IoU >= .5 mit maximalem 1:1-Matching; Kern eng/breit, Vollschema getrennt; Type-agnostic und Oberklasse als Diagnostik. Native, gemeinsam konfigurierte und best-of Ergebnisse separat; keine automatische Übertragung von Decoder-Scores auf Wahrscheinlichkeit. Vollständigkeit nach Klasse, Feld, Sammlung, Textlänge, nested, gekürzt, seltene Klassen; echte nicht annotierte Entität vs FP adjudizieren. Zusätzlich system-spezifische Fehler und Coverage ausgeben, besonders entgangene oder mehrdeutige LLM-Offsets und ungültige/trunkierte Ausgaben. Laufzeit pro Objekt/1000 Wörter, Modellstart, Indexbau, RAM, CPU, tatsächliche Tokenzahl und Kosten; Zeiten über unterschiedliche Hosts/Lasten nicht direkt als Geschwindigkeitssieger werten.

TOP10 bleibt Dev. Annotation der unabhängig gezogenen 50er-Stichprobe vor Schwellen-/Fusionsoptimierung planen; geeignete Schichtung und Support, Blindannotation (nicht nur Modellpool), Doppelannotation/Adjudikation einer Teilmenge, negatives Beispiel und Richtlinie für historische Namen/Datumsgranularität/Typgrenzen. Testdaten sperren. Vorannotation ist kein Gold; keine Signifikanz oder generalisierbare Modellrangfolge. Alternative: Entwicklungssatz erweitern und unabhängigen Test mit ausreichendem seltenem Klassen-Support separat ziehen; Größe nach Aufwand und gewünschter statistischer Aussage. Keine automatische Optimierung auf TOP10.

## 4. Orchestrierungs-Hypothesen (nicht entschieden)
Ein gemeinsamer Mention-Vertrag: Objekt-ID, Quellfeld, Originalspan, Unicode-Offsets, Klasse, Modell/Regel/Version, native Evidenz/Score, Verarbeitungskonfiguration, Status, Kandidaten-ID separat. Unveränderliche Quellen und Rohoutputs, deterministische Deduplikation innerhalb eines Arms; konkurrierende Typen/Spans und wechselseitige Evidenz beibehalten; keine simple Union als Produktiv-Ergebnis.
- Kuratierter Gazetteer eigenständig (Straßen, historische Aliasse, bekannte Namen) und zusätzlich Kandidatenbeleg für andere Verfahren.
- GLiNER2 breites Basismodell, Multi21 optionaler Konkurrent; Flair/SBB gezielt Kernklassen (Ressourcen/Qualität prüfen); GL05 Bauwerk-Arm lediglich Hypothese. HeidelTime/Regex für Zeitangaben als Spezialpfad. Kein vorweggenommenes Produktionsrouting.
- LLM sowohl unabhängiger Erkennungspfad als auch später, getrennt evaluiert, Prüfer/Nachsuche. Router nicht allein Score-basiert: stille FN haben keinen Score; Dissens, Katalogsignale ohne NER, Feldtyp, Länge/Dichte, seltene Klassen, unklare Fragmente. Zufalls-Audit nicht eskalierter Texte.
- Baseline vs Union vs Intersection vs Klassenrouting vs Kaskade vs LLM-Nachsuche/Verifier auf gleichem gesperrtem Test; Recall/Precision, marginaler belegter Ertrag, Kosten und Reviewlast. Kein Meta-Modell ohne ausreichende Trainingsdaten. Kalibrierung pro Modell/Klasse auf Dev; Lernkurven Fine-Tuning (Silver/Gold) erst mit gesperrtem Test, kein Trainingsauftrag jetzt.
- Hetzner 2 vCPU/22 GB, 1 Thread für Encoder, Datenvolume statt knapper Rootpartition, Read-only DB/OpenSearch und getrennte Laufumgebungen. Netcup nur generative Inferenz sequenziell/mit Sperre; keine Produktionsmigration. Revisions-/Abhängigkeits-/Lizenzprüfung, Offline-Smoke vor langer Inferenz, Hostcode und Checkpoint-Manifeste, atomare Exporte. Generatives JSON erzwingen und weiterhin semantisch prüfen.

## 5. Nächste Schritte als Vorschlag, nicht Freigabe
1. LLM01 R1 beobachten und Gemma/Qwen-Ergebnisse sichern; NuExtract isoliert reparieren und nur diesen Arm nachholen; keine weiteren Modelle ohne begründete Lücke. HeidelTime Freitext (mit Python-Baseline und klarer Datums-/Zeitevaluierung) nachholen.
2. Einheitliche Ergebnisauswertung der vier Wege: Kern/Vollschema, per Klasse/Feld, TP-Eindeutigkeit, Überschneidungen, Oracle-Recall als theoretische Obergrenze, unselektierte Union als Negativreferenz, Laufzeit/Reviewaufwand. Vorannotation nachprüfen; insbesondere strittige zusätzliche Treffer, nested und seltene Klassen.
3. Unabhängige Stichprobe/Guideline/Review definieren und sperren. Gezielt wenige Reparaturarme (Historic native Decoder, DICT historische Straßen/qualifizierte Aliasse, GL-Klassenkonfiguration/LLM Ausgabeökonomie) nur bei messbarer Lücke, keine pauschalen weiteren Modellrunden.
4. Entscheidungsexperiment für minimalen robusten Stack und Routing, inkl. Blindspot-Audit. Erst danach kontrollierter 1.898er Lauf, Skalierungsabschätzung zur großen Sammlung, getrennte Datenhaltung und fachliche Abnahme. 2.4b/c anschließend getrennte Quell-Gates. Originalexport 2.1/2.3 nicht vorwegnehmen.
5. Gemini-Zweitmeinung zum Gesamtstand einholen, konkrete Gegenargumente und Alternativen prüfen; keine Empfehlungen als beschlossen darstellen.

## 6. Auftrag für unabhängiges Review
Bitte vier Dimensionen kritisch prüfen, nicht bloß bestätigen: **Methodik** (faire Vergleichbarkeit, Gold, Span-/Typ-/Quellenregeln, kalibrierte Fehler), **Optimierung** (welche wenigen Änderungen bringen Substanz, welche Modelle/Arme streichen, Spezialklassen/HeidelTime, LLM-JSON/Template/Tokenökonomie), **Orchestrierung** (minimaler Stack, Routing mit FN-Audit, Mensch-in-der-Schleife, getrennte Linking-Schicht und skalierbare Ressourcen), **Next Steps** (konkrete priorisierte Experimente mit Ziel, Aufwand, Messgrößen, Akzeptanz-/Stop-Kriterien, Abhängigkeiten). Bitte vorläufige Referenzwerte nicht mit Gold verwechseln, belegte Befunde von Hypothesen trennen, Aussagen über SOTA/Kompatibilität möglichst mit überprüfbaren Quellen belegen; offene Evidenz ausdrücklich benennen. Keine automatischen produktiven Schritte. 
