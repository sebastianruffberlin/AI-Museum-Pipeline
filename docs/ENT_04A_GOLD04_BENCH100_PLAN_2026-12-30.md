# BENCH100 – Entwurf zur Entscheidung nach Gemini- und Claude-Review

> **Historischer Stand vom 30.12.2026.** Die hier beschriebene menschliche Abnahme bzw. BENCH100-Sperre vor dem Pilot-Vollauf wurde durch die Entscheidung für eine ausschließlich KI-gestützte Silver-Referenz und den lokalen Versuchs-Vollauf ersetzt. Die alten Befunde bleiben als explorative Diagnostik erhalten. Kein unabhängiger Gold-Benchmark und keine produktive Freigabe. **Aktueller Arbeitsstand:** [01.01.2027](ENT_STATUS_2027-01-01.md).

## Abhängigkeit und Sperren
GOLD04 stellt nur Kandidaten zur Prüfung her. Menschlich geprüfte finale
Referenz + dokumentierte offene/ausgeschlossene Fälle, Version/Dateihash,
19 Felder und Offsetregeln sind Pflicht. TOP10 und 20 DEV sind für
Entwicklung, niemals für unabhängige Leistungsangaben. 80 TEST bleiben
bis zur Versiegelung der Konfiguration unzugänglich. Keine gemeinsame
Auswertung beider Partitionen als "Test". Die 70/30 Auswahl ist keine
einfache Zufallsstichprobe; representative/challenge getrennt ausweisen.
Die genauen Zeilen, Tags, Schwellen, Fenster und Pakethashes erst nach
dem Review festlegen. Kein Modelltraining jetzt.

## Geplante Vergleichsarme (Vorschläge, kein Startauftrag)
| Arm | Zweck | Host / Modus |
|---|---|---|
| GL2 fester GL02 en_labels Feld .5 | etablierte feine Baseline | Hetzner |
| GL2 GL06 alle + gemeinsame bzw. Klassen-Schwellen | Optimierung nur DEV | Hetzner, Rohscores einmal |
| Flair German Large | Kernklassenerkennung | Hetzner |
| SBB | Kernklasse und Kostenalternative | Hetzner |
| DICT kuratierte Straßen, typed/strict | Kandidaten-/Spezialwert | Hetzner, bestehende GND-Indizes |
| Zeit GL2, Python, HeidelTime | Spezialdiagnostik, 8 Freitextfelder | Hetzner |
| Sauerkraut Bauwerk | Spezialhypothese nur auf ausreichendem Support | Hetzner |
| Gemma direkte Extraktion Feld | Gen. Referenzarm | Netcup |
| GL2 + selektiver Judge-Filter | Precision | Netcup |
| GL2 + Filter + Nachsuche | marginaler Recall für Mehrkosten | Netcup |
| Union/Oracle/Consensus | Diagnostik, nicht Produktionspfad | offline |

Gemma Feldmodus auf 100 bei TOP10-Dichte wäre sehr teuer an CPU-Zeit.
Zunächst DEV messen, danach Ressourcengate für die vorab versiegelten
TEST-Arme; keine selektive Testteilmenge nach bekannten Labels. Bei
Budgetbegrenzung eine vorab definierte Teilstichprobe für teure Arme
UND identische Vergleichsarme auf genau dieser Teilstichprobe, explizite
Coverage/Unsicherheit; keine vermischten Ranglisten. 
Weitere Modelle ausschließlich bei belegter Lücke. Kein Vollscan pro
DICT-Variante; Automat einmalig bauen, cached Treffer filtern, Scope und
Index-Snapshot dokumentieren. Modelle/Runtime/Prompt/Backend pinnen,
reparierten Hostcode aus den tatsächlichen Läufen sichern.

## Entwicklung (DEV)
Unveränderte Feldtexte inklusive Leerfelder, 19 Felder. Für GL2 gemeinsame
Score-Grenzen, begrenzte klassenspezifische Anpassung nur bei ausreichendem
DEV-Support. Kleine Klassen zurück auf gemeinsame Schwelle, nicht frei
optimieren. Ablation mit und ohne Stütze aus Kernmodellen/DICT, keine
Mapping-Halluzination von MISC zu Spezialtyp. Router ohne Referenz:
Dissens, Zeichen-/Entitätsdichte, Spezialklassensignal, strukturierte
Feldhinweise. Festgelegte Eskalationsraten plus Zufallsaudit nicht
eskalierter Felder. Gemma Judge entscheidet IDs, Nachsuche exakte Spans.
Definiere vor TEST welche Kandidaten akzeptiert, verworfen oder als
unsicher exportiert werden. Rohkonfidenzen verschiedener Modelle nicht
ohne Kalibrierung vergleichen. Freeze: Code, Modell, Hyperparameter,
Router, Eingabe-Hash, Labelmapping, Datums-/Nestingregeln, Metrik und
Akzeptanzkriterien. Reviewer erst nach Freeze mit TEST-Labels auswerten.

## Messung
- Exact: Objekt, Feld, Unicode-Start/-Ende, feine Klasse. Deduplizierte
  Spans, P/R/F1 micro und macro, TP/FP/FN je Klasse. Fehlende Modellklassen
  nicht als faire Vollschema-Vergleichsbasis nutzen.
- Relaxed: typgleich, Zeichen-IoU >= .5, optimales 1:1-Matching.
  Span-only und identitätsunabhängige Kernklassen (PER, LOC_ALL, ORG_ALL)
  zusätzlich; exact/relaxed getrennt. Mehrfachlabels/Nesting explizit,
  keine willkürliche Auflösung. Unsupported Klassen und Fehler/Trunkierung
  gesondert ausweisen. Keine unvollständig verarbeiteten Felder still aus
  Nenner entfernen.
- Objekt-Bootstrap (gepaarte F1-Differenzen, 95%-Intervalle, feste Seeds),
  nach Designarmen/Partitionen. Je Klasse Support und Fehlerbeispiele;
  geringe Fallzahlen markieren, keine sicheren Rangfolgen ableiten.
- Getrennt nach strukturiert/Freitext, Textlänge, Quellenfeld, Designarm,
  seltenen Klassen, leeren Feldern und Datenqualitätsflags.
- Coverage, neue zutreffende Spans gegenüber Baseline, übersehene Spans
  in nicht gerouteten Feldern, False-Positive- und Boundary-Regressionsrate.
- Modellstart, Inferenz s/Objekt/1000 Wörter, CPU, RSS, Trunkierungen,
  reale Aufrufe, bezahlte Tokens, Kosten und Reviewaufwand. Zeiten je Host
  separat; keine belastbare Extrapolation aus TOP10 allein.
- Ergebnisse auf TEST einmalig. Keine Schwellen/Labels nachträglich
  anhand des TEST nachziehen. Neue Iteration erfordert neues Testset.

## Entscheidungs-Gate
Die Qualitätsschwelle, zulässige Kosten/Objekt, maximaler
Eskalationsanteil und menschlicher Reviewaufwand werden nach beiden
Gegenreviews gemeinsam festgelegt. Eine Kaskade nur, wenn der marginale
Ertrag auf TEST gegenüber GL2 und direkten Spezialpfaden den Aufwand
rechtfertigt. Bei fehlendem Support kein Scheinentscheid. Danach
kontrollierter Lauf über die 1.898 eingefrorenen Pilotobjekte mit
Abnahme-/Audit-Sample, Ressourcenmessung und Rohoutput, keine
DB-Schreiboperation vor Freigabe. 2.4b/c als neue Quellen separat
validieren, gleiche grundsätzliche NER-Verfahren und angepasste
Quellen-/Feldabdeckung.

Dieser Plan ist keine fertige Modell-Inferenzsoftware. Der BENCH100-Runner
wird erst nach den beiden Reviews und Beschluss der konkreten Arme gebaut,
damit nicht ein ungeprüftes Design für teure Modellaufrufe festgeschrieben
wird.


## GOLD04 Vorbereitung (30.12.2026)
Code-only AIO SHA256 `8302ce224c2912fb6763c863cc34d708a83e0113c64f308932e2a8122041f84f`. 5 Unit-Tests, tatsächliche 3 Pilot-PASS-Artefakte/Raw-Response/Offsets revalidiert: 109 Kandidaten, 99 unanimous_clear, 9 mixed, 1 unanimous_uncertain. Incomplete-run gate getestet; keine 100er Goldreferenz erstellt. 60 Jobs erforderlich, keine API-Aufrufe, blind holdback 4 DEV/16 TEST nach Auswahlarm proportional, keine automatische Konsensfreigabe. Gemeinsame Gegenreview-Unterlage SHA256 `c9f7d665b7e4d81ad887d0ea7cf5a5391ea945d55213fb84c2fbc15d8eec31b3` privat geliefert; externe Antworten offen. Kein BENCH100-Runner vor dem Review.


## Fortschreibung GOLD03-Reparatur / GOLD04 R2 (30.12.2026)
Hostlog: erster Vollauf 56/60 reguläre PASS, vier einzelne Offset-/Evidencefehler bei ansonsten vollständigen Antworten. Vier fehlgeschlagene Versuche archiviert; gezielter Wiederholungslauf 59/60 PASS. Letzter Fall Fable dev_03: genau eine Unicode-kanonisch äquivalente NFC/NFD-Abweichung in einem unsicheren WERK-Kandidaten, anhand des Originalfeldes identifiziert. Ein separater, nachweisbarer Korrekturpfad wurde bereitgestellt; Host-PASS_WITH_REPAIR noch nicht gemeldet. Keine weitere API-Anfrage nötig. R2 ZIP SHA256 `00431a108c9735f1fc136bcc71fce4eda3a7fb9e573b00c66cb159ffb73a6edd`, 9 Tests (4 synthetische Unicode-Prüfungen zusätzlich), tatsächlicher 3er-Brückenpilot erneut bestanden. R2 akzeptiert nur diesen konkreten Sonderfall, prüft Original-/Kopiehashes, Validator, eindeutige kanonische Äquivalenz und Ausschluss semantischer Änderungen, getrennte Manifestzählung. Vollständigen GOLD04-Hostlauf noch nicht bestätigt. Keine Goldlabels generiert; fachliche Unsicherheit bleibt bestehen. Beide Gegenreviews sprechen für eingeschränkte DEV-Freiheitsgrade, exakten GL2-only-Judge als neuen Benchmarkarm, getrennte Struktur-/Freitext- und faire flache Kernmetrik; genaue human-review- und BENCH100-Arme nach tatsächlicher Kandidatenstatistik festlegen.


## GOLD04a: tatsächlicher Hostbefund (30.12.2026)
9/9 Hosttests, 60/60 verifizierte Jobs: 59 reguläre PASS + eine separat revalidierte Unicode-Korrektur. Manifeststatus CANDIDATES_ONLY_NOT_GOLD. 20 DEV/80 TEST bleiben getrennt; 4 DEV/16 TEST blind holdback nach Designarm. Kein neuer API-Aufruf für GOLD04. Quell-/Prompt-/Outputhashes im privaten Manifest. Keine TEST-Rohdaten, IDs oder Einzelspans im Repo.

| Konsenskategorie (exakter Span+Typ) | DEV | TEST | Gesamt |
|---|---:|---:|---:|
| Unanimous clear | 294 | 1301 | 1595 |
| Unanimous mixed | 31 | 156 | 187 |
| Unanimous uncertain | 11 | 83 | 94 |
| Majority (2/3) | 24 | 179 | 203 |
| Single (1/3) | 37 | 203 | 240 |
| Union | 397 | 1922 | 2319 |

Konsens Span+Typ 1876/2319 (80,90%), einstimmig clear 1595/2319 (68,78%); 724 Kandidaten (31,22%) nicht einstimmig clear, darunter 443 mit nur 1–2 Stimmen. 724 ist keine Zahl tatsächlicher Fehler oder finaler Prüffälle: Nesting/Overlap, Leerfelder, korrelierte Auslassungen, Blindannotation und Audit ergänzen. DEV clear-Anteil 74,06%, TEST 67,69%; kein Qualitätsranking und kein TEST-gestütztes Tuning. Modell-Mention-Summen Astra 2180, Fable 1999, Neon 2095, insgesamt 6274 Stimmen. Erfolgreich übernommene Antworten kosten 25,50493 USD (Astra 4,6304496; Fable 12,097912; Neon 8,77656840). Gesamt-API-Ausgaben inkl. früherer Fehlversuche, Wiederholungen und Smokes höher; finalen Keyverbrauch nicht gemeldet.

DEV-Kandidaten nach Typ: ZEIT 126, ORT 88, PERSON 64, BAUWERK 31, ORGANISATION 17, UNTERNEHMEN 17, STRASSE_PLATZ 16, WERK 16, VERANSTALTUNG 8, EREIGNIS 6, PRODUKT 5, ADRESSE 3, MARKE 0. Das sind Union-Kandidaten, kein Gold-Support. Insbesondere keine unabhängigen Klassenschwellen für seltene Klassen aus diesem Befund. Keine Änderung des eingefrorenen TEST-Designs.

Nächstes Gate: GOLD04b nach den zwei Gegenreviews. Zuerst blind ausgewählte Texte ohne Vorschläge prüfen, nach Möglichkeit durch zwei fachliche Annotatoren; dann widersprüchliche, unsichere, seltene, überlappende Kandidaten plus Zufallsaudit aus Konsens und leeren Feldern. Gepoolte, unvollständig geprüfte Labels bleiben als Silver gekennzeichnet; vollständiges Gold nur bei tatsächlich vollständig geprüften Feldern einschließlich negativer Felder und ergänzter Auslassungen. Personaleinsatz, Kriterien und Review-UI noch zu entscheiden. BENCH100 erst nach DEV-Referenz und Parameterfreeze; TEST-Labels vom Entwicklungsteam fernhalten.


## Nutzerentscheidung: keine menschliche Qualitätsprüfung (30.12.2026)
Sebastian bestimmt ausdrücklich: Alle Qualitätsprüfungen im aktuellen Vorhaben erfolgen mittels Algorithmen und LLM-Judges, **keine menschliche Annotation oder Adjudikation**. Die älteren Vorschläge einer menschlichen Abnahme sind damit für diesen Arbeitsstand überholt. Die Referenz wird als `AI_ADJUDICATED_SILVER` geführt (Arbeitsname GOLD100 bleibt), niemals als menschlich bestätigter Goldstandard. Jede später berichtete Kennzahl ist Übereinstimmung mit einer KI-gestützt adjudizierten Referenz; gemeinsame Auslassungen und Modellfamilien-Bias bleiben mögliche Fehler. Keine 1.898er Freigabe auf Basis bloßer Konsensquote.

### GOLD04b – vorgeschlagene automatische Prüfschritte
- B1 deterministischer kompletter Pool-Audit: 2.319 Kandidaten, 6.274 Stimmen, exakte Originaloffsets, Typ-/Boundary-Konflikte, erlaubtes Nesting, Wiederholungen, Feldtypen, markierte Kürzungen. Algorithmische Prüfung von Verankerung und Format, keine scheinbare semantische Wahrheit. Alle 724 nicht einstimmig klaren Kandidaten plus Konflikte/seltene Klassen priorisieren.
- B2 quellenblinde semantische Judge-Prüfung: Kandidaten gruppiert nach Originalfeld, keine Modellnamen, Scores oder Zahl der Stimmen; vollständiger Originaltext, Kandidaten-ID, Span, Typ. Zwei unabhängige Urteile accept/reject/retype/boundary_change/uncertain; nur wortgetreue, deterministisch revalidierte Änderungen. Bei Dissens ein drittes unabhängiges Urteil oder explizit ungeklärt, kein erzwungener Mehrheitsentscheid. Audit-Probe einstimmig klarer Kandidaten und Leerfelder geschichtet nach Designarm und Feldart.
- B3 Blind-Nachsuche auf bereits ausgewählten 4 DEV/16 TEST-Objekten, ohne Kandidatenliste und ohne vorherige Judge-Ergebnisse; zusätzliche exakte Kandidaten abgleichen und separat adjudizieren. Modellfamilien möglichst variieren, keine Behauptung familiärer oder menschlicher Unabhängigkeit. Zusätzliche Treffer und Abweichungen sind Diagnose möglicher gemeinsamer Auslassungen, kein gemessener wahrer Recall.
- B4 getrennte Referenzvarianten: ursprünglicher Triple-Konsens, bestätigte/abgelehnte/ungeklärte KI-adjudizierte Kandidaten, Abweichungen nach Klasse/Feld und Judge-Familie; Sensitivitätsvergleich inkl. Ausschluss von Stimmen derselben Modellfamilie, soweit sinnvoll. Nicht beobachtete Treffer werden nicht automatisch als echte Negativlabels gewertet. Keine Vermengung von DEV und TEST. Testreferenz einfrieren, bevor Benchmarkergebnisse betrachtet werden. Spätere Systemkandidaten außerhalb der Referenz nur in separat registriertem, quellenblindem Audit auswerten, nicht rückwirkend unprotokolliert den Primärbenchmark verändern.
- API-Aufrufe erst nach Festlegung der konkreten Judge-Modelle, Schema, Auftragsumfang, Kostenschätzung und genehmigter Budgetgrenze. Chronologische Logs, Rohantworten und Hash-Manifeste erhalten. Kein menschliches Gold im aktuellen Workflow; keine neuen bezahlten Aufrufe durch diese Dokumentation.
