# ENT_04A – zweite unabhängige Gemini-Gegenprüfung, 29.12.2026

Bezug: [konsolidierter Status](ENT_04A_STATUS_REVIEW_2026-12-29.md). Tatsächlich über die Gemini-Weboberfläche im Modus Auto (konkretes Modell nicht ausgewiesen, nicht angemeldet) angefragt, zwei Gesprächsrunden. Gemini erklärte ausdrücklich keinen direkten Live-Zugriff auf das Repo; verarbeitet wurden öffentlich dokumentierte aggregierte Zahlen, keine Museumsrohtexte oder privaten Ergebnisarchive. Keine unabhängige Prüfung der Modellkarten, Software oder Rohbefunde. Gesprächsbeleg: https://gemini.google.com/app/5a3ff55bc9192c77 (Gastunterhaltung, dauerhafter Zugriff nicht garantiert). Keine neue Produktions-/Compute-/Trainingsfreigabe. Der frühere Review vom 28.12. bleibt erhalten.

## 1. Auftrag und kritischer Reviewverlauf

Auftrag: alle vier NER-Wege auf Methodik, Optimierung, Orchestrierung und nächste Schritte mit konkreten Experimentspezifikationen, Abbruchkriterien, Evidenzgrenzen und priorisierten Alternativen prüfen.
Erste Antwort: unzureichend unabhängiges Gold, keine belastbare LLM-Qualität, keine unselektierte Modellunion, Fine-Tuning verfrüht, Modelle erst verschlanken. Vorgeschlagen wurden Aho-Corasick für bekannte Straßen/Orte und ein starker neuraler Extraktor, primäre Stabilisierung SBB/GLiNER2 und optional Batchlauf. Die Antwort enthielt jedoch klare Fehlinterpretationen; in der Folgefrage korrigiert:

| Erste Gemini-Behauptung | Korrektur / Bewertung |
|---|---|
| 240 Calls pro Objekt | 240 je Modell für alle 10 Objekte (24 je Objekt im Mittel), 720 geplant insgesamt; vier frühe Gemma-Calls keine Produktionskostenmessung. |
| 200 Objekte aus 525 Spans | 525 Spans stammen aus 10 Dev-Objekten; 50er-Stichprobe aus den 1.898 prüfen. 200 doppelt annotierte Objekte und 1–2 Wochen sind unbegründete Vorschläge. |
| Alle DICT-Alias-Treffer schon von GL/BERT abgedeckt | Nur Personen und Straßen wurden vollständig durch großzügige kombinierte Modellunion überlappt. Ort/Org teilweise ohne Modellevidenz, Qualität unbestätigt. |
| Historische Straßenaliase schwach | Nicht getestet; keine Aussage über Qualität. |
| Union-F1 sinkt wegen nicht harmonisierter Offsets | Originaloffsets sind validiert und vereinheitlicht. Zusätzliche ungematchte Kandidaten verringern Übereinstimmung; Ursachen (echte FP, fehlende Vorannotation, Grenzen, Klasse) müssen adjudiziert werden. |
| Modellzoo ist Produktionsstack | Alle sieben Zero-shot-Checkpoints und vier klassische Modelle sind bewusst verglichene Experimente, keine parallele Produktionsarchitektur. |
| 2.4a braucht nur PER/LOC/ORG; Linking ist 2.4b/c | 13 fachliche Zielklassen bleiben. 2.4b/c unterscheiden Textquellen, Linking ist eigene Aufgabe. |
| Kappa >= .80 und F1 Kern >=75% / Vollschema >=65% als Abnahme | Nicht begründet; keine Übernahme ohne Fachziel, Referenzqualität und Mindestnutzen. |

Gemini korrigierte die Call-/Datengröße, Vollschema, Trennung Linking und Offset-Harmonisierung in Runde zwei. Es bestätigte die sinnvolle Architekturtrennung, machte aber weitere unzutreffende Annahmen: 1898 ist die Objektanzahl, kein Jahr und kein Verwaltungs-/Kirchenbuchkorpus; LLM01 hat keine Few-shot-Beispiele; DICT-Aliasse sind bereits untersucht, nur historische Straßenaliasse nicht. Die Behauptung, HeidelTime sichere korrekte Normalisierung, ist nicht belegt; hier werden explizite Zeitspans bewertet. Ähnliche Sätze zu cachen kann Entitäten verfälschen; nur identische versionierte Inputs bzw. exakte Prompt-Präfixe sind sichere Optimierungsansätze. Routing nur bei bereits erkanntem Verdachtspunkt behebt stille FN nicht; auch reine Text-/Feldsignale und Zufallsaudit nötig. Kein Nachweis, dass Standardklassen generell unwirtschaftlich für Zusatzpfade sind. Keine neue SOTA-Evidenz.

## 2. Methodik – nutzbare Punkte und Präzisierungen

Gemini: kleine menschlich validierte Stichprobe, span-level Agreement statt globaler Kappa-Schwelle, seltene Klassen ergänzend (Vorschlag <20 Instanzen). Kein Modellvergleich als objektive Qualitätsaussage vor Gold. Trennung Extraktion/Linking und gleicher Kontext bei Modellvergleich.
Konsolidierung:
- TOP10 ausschließlich Dev; Referenz wird nicht zu Gold erklärt. Die vorhandenen 50 nicht nachträglich nur auf hohe Textdichte selektieren: Überschneidungen und Samplingdesign prüfen, vorhandene Auslosung als Hauptstichprobe unverändert halten, ergänzende Rare-Class-Challenge separat ausweisen. <20 pro Klasse ist nur pragmatischer Trigger, keine statistische Mindestgarantie. Fälle ohne positive Erwähnung einschließen.
- Guidelines an TOP10 und ggf. zusätzlichem Dev-Material, fachlich begründete Klasse/Span/Nesting und Datierungsgranularität; vollständig blind annotierte Teilmenge, unabhängige Doppelannotation, Adjudikation inklusive von allen Modellen übersehener Spans. Span-level exact/relaxed F1 zwischen Annotierenden, per Klasse und Support; keine nachträgliche Auswahl günstiger Modelle am Test.
- Falls die 50 für Entwicklung benötigt werden, explizit Dev/Test trennen oder neues unabhängiges Testset ziehen. Schichtung nach Teilsammlung, Freitextlänge/Quelle, gekürzt, Gattung/Epoche; echte Häufigkeiten vom angereicherten Challenge-Set getrennt. Objektcluster und Unsicherheitsintervalle für gepaarte Unterschiede bei ausreichender Stichprobe.
- Kernvergleich eng/breit; Vollschema separat; drei LLM-Arme je Modell unabhängig und gleiches Set/gleiche Klassen, keine unfaire Summe aller 240 Calls als einzelne Produktionsstrategie. Metriken: strict/relaxed, native Coverage, ungelöste Alignment-Fälle, non-verbatim, Trunkierung, Ausgabevalidität, TP/FP/FN je Klasse/Feld, Token- und Inferenzzeit pro Objekt bzw. validierter zusätzlicher Erwähnung.

## 3. Optimierung und Orchestrierung

Gemini revidiert: nicht voreilig LLM streichen; drei messbare Varianten (A GLiNER2 + Zeitregeln, B selektives BERT/DICT, C selektive LLM-Nachsuche). Vorschläge bleiben Hypothesen und wurden in der Rückfrage explizit vorgegeben; Gemini ist hier ein kritischer Gesprächspartner, kein unabhängiger experimenteller Beleg für ihre Überlegenheit.

| Arm | Funktion | Vergleich |
|---|---|---|
| A0 | GLiNER2 allein, eingefrorene Dev-Konfiguration | kleinste breite Baseline |
| A1 | A0 + Python-Zeitregeln bzw. HeidelTime einzeln | zusätzlicher korrekter Zeitspan, FP durch Zahlen/Inventarnummern, Durchsatz |
| B1 | A1 + qualifizierte DICT-Treffer (Straßen, historische Aliasse) | neue geprüfte Spans, Homonym-FP, Aufwand |
| B2 | A1 + Flair oder SBB selektiv, separat prüfen; GL05 Bauwerk ggf. eigener Spezialarm | tatsächlicher marginaler Nutzen, Grenz/Typfehler, nicht einfach Union |
| C1 | beste A/B-Konfiguration + LLM-Verifikation vorhandener Kandidaten | Fehlalarme reduzieren, Recall-Verlust messen |
| C2 | beste A/B-Konfiguration + LLM-Neusuche in ausgewählten Feldern/Klassen | neue korrekte Erwähnungen, auch stille FN, kein blindes Kandidatenlimit |
| C3 (Kontrolle) | unabhängige LLM-Extraktion auf denselben vollständigen Inputs | theoretischer Zusatznutzen, Kosten-Qualitätsgrenze; Ergebnis LLM01 abwarten |

Vorab auf Dev festlegen: Trigger unabhängig von Modellscore (Feldname, Textlänge, benannte Muster wie Titel/Anführungszeichen, Adresse/Datierung, fehlender Treffer bei Katalogindikator, niedrige Dichte, Konflikte, unbekannter Name, Typgrenze); Score/Dissens zusätzlich; Zufallsaudit aus nicht eskalierten Fällen für stille FN. Keine harten Identitäts- oder GND-Filter. Alle Spans und Quellen behalten, Auswahlstatus getrennt. Alternativen einzeln/als Kaskade bewerten, Pareto-Linie Qualität vs CPU-Zeit, Token und Reviewaufwand. Netto-Gewinn: tatsächlich neue korrekte Spans minus zusätzlich falsche Kandidaten (Gewichte fachlich festlegen), entfernte korrekte Spans separat; Precision@Review, Minuten pro validiertem Zusatzfund, kostengewichtete Klassenmetrik und Recall auf nicht eskaliertem Audit. Kein Modellscore als kalibrierte Wahrscheinlichkeit ohne Nachweis.

LLM-Optimierung erst nach vollständiger LLM01-Auswertung: 190 Feldcalls vs 10 Kontextcalls vs 40 Gruppen-Calls auf gleicher Evidenz vergleichen; 19 vs 1 bzw. 4 Calls je Objekt. Kürzere Feld-IDs, kompaktere Klasseninstruktionen, Evidence nur soweit Alignment sicher bleibt; Eingabe und Ausgabe-Token, Prefill/Decode separat, identische Präfixe cachen (kontrolliert, keine unsicheren semantischen Caches), Batch/Multi-Slot nur nach isolierter CPU/RAM-Messung, ursprüngliche Ergebnisse nicht überschreiben. Ein Objekt pro Kontext, kein semantisch ungetestetes Zusammenquetschen unterschiedlicher Objekte. Schema-Zwang und unabhängige Probe, native Modelltemplate, Originaltext-Validierung unverändert; Effizienzänderungen gegen Referenz und gleiche Inputs als separater Arm testen. Keine behauptete verlustfreie Kürzung ohne Nachweis. Fine-Tuning/Distillation vor unabhängiger Referenz und Fehleranalyse zurückstellen.

## 4. Priorisierte nächste Schritte – Synthese, kein Auftrag

| Priorität | Test | Gate / Ergebnis |
|---|---|---|
| P0 Betriebsabschluss | R1 Gemma/Qwen auslaufen lassen, NuExtract-R2 isoliert mit offiziell gerendertem Template und erneuter Schema-/Smoke-Probe; Hostcode/Binary/Image/Hashes sichern | Alle geplanten Calls registriert oder explizit unvollständig; keine stillen Fallbacks; technisch valide Antwort je Arm und Fehlerquote dokumentiert. Keine laufenden Jobs unterbrechen. |
| P0 Spezialzeit | HeidelTime Freitext vs Python und GLiNER, gleiche TOP10, Originalspans und Granularität; vorbereitete Java-Runtime auf Hetzner | Gegenwärtig nur Hypothese; Mehrertrag und FP je Zeittyp, keine stillen Normalisierungen. |
| P0 Ergebnisse | Vier Methoden gemeinsam auswerten, vorhandene Rohspans adjudikationsfähig exportieren, Fehler nach Typ/Feld/Span, Laufzeit/Reviewlast | Gemeinsames Mention-Format, nachvollziehbare Audit-Rohdaten. Noch kein Produktionsranking. |
| P1 Qualität | Guidelines, blind/doppelt/adjudiziertes Gold; 50er-Auswahl prüfen und ggf. zusätzliche Rare-Class-Teilmenge getrennt ziehen | Testset vor Auswahl/Schwellen/Fusion sperren; Support und Agreement ausweisen; Aufwand erst aus mehreren vollständig bearbeiteten Objekten hochrechnen. |
| P1 Gezielte Reparaturen | DICT historische Straßen/qualifizierte Aliasse; Historic nativer Decoder nur falls Nutzen plausibel; GL05 Bauwerk, Spezialklassen-Definitionen; LLM Kontext/Schema-Ökonomie | Jeder Arm mit klarer Messlücke und inkrementellem Gewinn; kein neuer Modellzoo. Ohne zusätzlichen belegten Nutzen nicht weiterführen. |
| P2 Architektur | A0/A1/B1/B2/C1/C2 plus unabhängige LLM-Kontrolle; Regeln auf Dev einfrieren, gepaarter unabhängiger Test und FN-Audit | Minimalen Pareto-Stack auswählen, fachliche Abnahmegrenzen vor Test definieren. Keine feste F1-Schwelle aus Gemini übernehmen. |
| Danach | kontrollierter 1898er Lauf, Skalierungs-/Kostenmessung, getrennte Datenhaltung, später 2.4b/c eigene Quelltests | Erst nach Entscheidung. Fine-Tune und Produktionsintegration separat freigeben. |

Keine Aussage über LLM-Qualität, realen Durchsatz, endgültige beste Modellfamilie oder Produktionskosten aus bisherigen Daten. Die explorative Phase nahezu komplett, noch kein fachlicher Abschluss. Gemini-Review liefert vor allem Bestätigung der Notwendigkeit einer gezielten Entscheidungsphase; aufgrund obiger Fehler nur begrenzte eigenständige neue Erkenntnisse. 
