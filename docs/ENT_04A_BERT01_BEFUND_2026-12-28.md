# ENT_04A_BERT01 – Befund und Methodenvergleich (28.12.2026)

## Entscheidung in Kurzform

Technischer Abschluss aller fünf Testarme auf gewöhnlichem Hetzner, kein Produktivdeployment. Ansatz 2 (klassisch trainierte NER) ist auf der TOP10-Entwicklungsstichprobe exploriert. Flair German Large und SBB sind für Kernentitäten ernsthafte Ergänzungskandidaten; GLiNER2 bleibt Referenz für das breite flexible Schema. Historic Large FP32 zeigt auffällige Grenzfehler, daher vor Ausschluss einen getrennten, vorab definierten Grenz-/Decodervergleich prüfen. INT8 ist auf diesem Host kein Geschwindigkeits- oder Speichergewinn. AjMC bringt im vorliegenden Museumskorpus keine belastbare Zusatzleistung für Werk/Zeit und scheidet vorläufig als allgemeiner Kandidat aus. Kein formeller Qualitätsabschluss ohne unabhängige Annotation.

## Eingaben und Integrität

- Zehn besonders metadatenreiche Objekte, 19 museale Originalfelder, 190 Feldaufrufe bzw. 10 Objektaufrufe je Kontextvariante; vier Beschreibungen gekürzt. Nicht repräsentativ für 1.898 Pilotobjekte oder sämtliche Sammlungen.
- TOP10 SHA256 `9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add`; Referenz v01 SHA256 `46031872fabd52a8c5fd97fcfe52844d29949e64da773cb555231f5705097690`. LLM-Vorannotation mit 461 Hauptspans, 57 verschachtelten Spans und 7 separaten Markenspans (=525; menschliche Prüfung offen). Für Kernvergleich Haupt+Nested, Marken nicht in Kernvergleich. Für Datums-/Werkvergleich ebenfalls Haupt+Nested.
- Ergebnisarchiv `ENT_04A_BERT01_Ergebnisse.zip`, SHA256 `76a2ffb5bb40b3a0d38dc3d46f35b8000f3727a0a9a3afc606760f1be62b7109`, ZIP-Integrität geprüft; alle fünf COMPLETE-Marker. GL01–GL05 inkl. GL25 (GL01/02 gleicher Modellcheckpoint, andere Protokolle) mit gleicher Eingabe-SHA und gespeicherten Spans erneut ausgewertet. Jede Vorhersage und jeder Referenzspan auf Textgleichheit gegen Originalfeld geprüft (Unicode, nullbasiert/exklusives Ende); keine Verletzungen. Keine Rohtexte oder private Ergebnisarchive im Repo.
- Modell-native Decodierung/Schwellen: BERT ungeschwellte native Entscheidung; GL-Arme gespeicherte Vorhersagen bei ursprünglicher Schwelle (keine erneute Inferenz); Unterschiede in Fensterung/Native-Decoder und Scores ausdrücklich keine reine kontrollierte Modellrangliste.

## Native Ergebnisse und Ressourcen

| Arm | Feld / Kontext128 / Kontext lang: Spans | Feld / Kontext128 / Kontext lang: Sekunden | Summe s | Peak RSS GiB |
|---|---:|---:|---:|---:|
| Historic FP32 | 298 / 281 / 262 | 90.4 / 75.4 / 69.4 | 235.1 | 1.86 |
| Historic INT8 | 298 / 279 / 262 | 200.7 / 100.0 / 84.5 | 385.2 | 2.84 |
| Flair Large | 307 / 306 / 305 | 409.3 / 427.1 / 416.5 | 1252.9 | 6.94 |
| AjMC | 242 / 284 / 284 | 28.1 / 25.5 / 26.7 | 80.3 | 1.43 |
| SBB | 265 / 253 / 252 | 129.8 / 94.4 / 85.5 | 309.8 | 1.73 |

Summierte objektweise Inferenzzeiten, nicht Gesamt-Wallclock inkl. Laden/Installation; CPU, 1 Thread, 2-vCPU-Host, unterschiedliche Zeitpunkte/Systemlast. Ressourcenmessung kein formaler Lasttest. HF FP32/INT8 0/35/36 außerhalb Feldgrenzen verworfene Spans (je Arm), Flair/AjMC 0/0/0, SBB 0/1/1. Kontextfenster mit künstlichen Feldüberschriften können Grenzüberschreitungen erzeugen; keine Zuordnung erzwingen. INT8/FP32 je 512 Subtokens begrenzt; eine 513-Token-Warnung beim Prüfen eines Kandidatenfensters vor Verkleinerung, kein Laufabbruch; Laufcode prüfte Länge vor Inferenz. Keine vollständige unabhängige Replay-Prüfung aller Modellinputs. Flair Budget 192, nativer FLERT Kontext 64; AjMC Budget 384, Kontext 0; SBB Budget 384. Feldisoliert bei Flair günstiger als größerer Kontext auf dieser Stichprobe.

Native Feldzahlen: Historic FP32/INT8 PER 86 LOC126 ORG55 MISC31; Flair PER93 LOC141 ORG46 MISC27; SBB PER102 LOC127 ORG36; AjMC pers87 loc24 work20 scope111 date0 object0. Native MISC/OBJECT/SCOPE nicht in Produkt-/Werks-/Markenklasse umgedeutet.

## Verfahren und fairer Vergleich

Dedup nach Objekt, Feld, Start, Ende und gemappter Klasse. Enge Definition: PERSON→PER, ORT→LOC, ORGANISATION/UNTERNEHMEN→ORG; breite Definition zusätzlich STRASSE_PLATZ/ADRESSE/BAUWERK→LOC. Native PER/PERS, LOC, ORG unverändert. Kein ORG bei AjMC, daher weder Null-Ergebnis noch Einbezug im dreiklassigen Vergleich. Referenz n=237 (eng: PER104 LOC82 ORG51) bzw. n=315 (breit: PER104 LOC160 ORG51); gemeinsamer PER/LOC n=186 bzw.264. Exact: identische Feld-/Spangrenzen und Klasse. Relaxed: IoU der Zeichenintervalle ≥0.5, gleiche Klasse/Feld/Objekt, deterministisches maximales bipartites 1:1-Matching (Nachbarn absteigend IoU, dann lexikalischer Tie-Break; Augmentierung); keine Mehrfachanrechnung. Mikro-F1 = 2*Treffer/(Vorhersagezahl+Referenzzahl), P/R gegen Vorannotation, nicht bewiesene Precision/Recall der Welt. Alle Prozentwerte gerundet.

### BERT Feldarm

| Modell | Enge P / R / F1 | Breite P / R / F1 | Breit relaxed F1 | Treffermenge breit |
|---|---:|---:|---:|---:|
| Historic FP32 | 38.6 / 43.5 / 40.9 | 47.9 / 40.6 / 44.0 | 76.3 | 128/267 |
| Historic INT8 | 38.6 / 43.5 / 40.9 | 47.9 / 40.6 / 44.0 | 76.3 | 128/267 |
| Flair | 58.9 / 69.6 / 63.8 | 79.6 / 70.8 / 75.0 | 82.7 | 223/280 |
| SBB | 61.1 / 68.4 / 64.5 | 78.5 / 66.0 / 71.7 | 76.2 | 208/265 |

Breite F1 nur Hauptspans (ohne Nested) als Sensitivität: 43.1 /43.1 /74.4 /70.1. Makro-F1 der drei Klassen (breit): 43.0 /43.0 /68.6 /65.5. Engere LOC-Zuordnung belastet klassische Modelle, weil sie Straßen, Bauwerke usw. regulär als LOC ausgeben. Breites Mapping honoriert die Kern-Erkennung, nicht die feinere GLiNER-Typendifferenzierung.

| Modell | PER exact/relaxed | LOC eng exact/relaxed | LOC breit exact/relaxed | ORG exact/relaxed | Gemeinsames PER/LOC breit exact/relaxed |
|---|---:|---:|---:|---:|---:|
| Historic FP32 | 50.5/83.2 |34.6/62.5|42.7/80.4|35.8/52.8|45.8/81.5|
| Historic INT8 |50.5/83.2|34.6/62.5|42.7/80.4|35.8/52.8|45.8/81.5|
| Flair |74.1/83.2|61.9/64.6|84.4/90.4|47.4/57.7|80.3/87.6|
| SBB |74.8/79.6|63.2/64.1|78.0/80.8|43.7/52.9|76.7/80.3|
| AjMC |35.6/51.3|32.1/35.8|18.5/20.7|n/a|27.2/36.3|

AjMC Werk/Datum separat: 20/19/20 WORK-Fundstellen, 0 exact Treffer gegen 16 Referenz-Werke; DATE 0 in allen Armen gegen 156 Referenzzeiten. Semantik-Smoke schwach: Faust wurde pers, 1808 scope. Scope ist kein Datum und wird nicht umgedeutet. Werkklasse in Kommentarliteratur hat andere Semantik. Kein Kandidat für die zusätzliche Datierung oder Werkerkennung auf dieser Stichprobe. Org bleibt allgemein schwierige Klasse. Nicht gematchte Fundstellen können echte, in der unvollständigen Vorannotation fehlende Erwähnungen sein.

### Vergleich Ansatz 3 auf denselben Kernklassen

F1 exact (%), breite Definition; je Feld und Kontext, GL01 Originalkonfiguration (= deutsche Labels der ersten Runde), sonst vorab einheitlich en_labels. Keine nachträgliche Auswahl des besten GL-Labels in dieser Haupttabelle. Klassische native Kontextfenster 128 sind nicht identische Fenster zu GL-Kontext. AjMC wegen fehlender ORG ausgelassen.

| Arm | Feld eng | Kontext eng | Feld breit | Kontext breit | Feld breit relaxed | Kontext breit relaxed |
|---|---:|---:|---:|---:|---:|---:|
| Historic FP32 |40.9|30.2|44.0|33.5|76.3|69.2|
| Historic INT8 |40.9|30.3|44.0|33.9|76.3|69.7|
| Flair |63.8|62.2|75.0|72.8|82.7|80.9|
| SBB |64.5|62.9|71.7|68.7|76.2|74.3|
| GL01 GLiNER2 |70.3|71.6|72.7|72.1|74.0|74.3|
| GL02 GLiNER2 |65.4|71.4|67.5|72.1|69.1|73.8|
| GL25 GLiNER2.5 |63.4|64.8|63.9|64.4|66.5|67.0|
| GL03 SauerkrautEL |64.6|67.3|64.8|67.8|72.5|74.0|
| GL03 Relex |65.3|67.0|67.2|66.4|69.7|68.1|
| GL04 Multi21 |55.3|62.5|62.5|69.5|64.8|71.6|
| GL04 NuNER |54.4|48.5|58.4|52.6|64.5|59.4|
| GL05 Sauerkraut NER |45.4|56.7|52.6|61.0|54.2|63.2|

Explorative Best-of-Varianten (nicht unabhängige Validierung): GL02 en_desc Kontext eng 72.7, breit 75.3; Flair Feld breit 75.0 (praktisch gleichauf; kein Signifikanznachweis), Flair breit relaxed 82.7. GLiNER2 erkennt darüber hinaus explizite Spezialklassen, weshalb kein 13-Klassen-F1 für klassische Encoder angegeben wird. Multi21 bleibt ein breiter Vergleichskandidat entsprechend GL05-Befund; diese neue Tabelle bezieht sich nur auf Kernklassen, nicht auf den dortigen Vollschemavergleich. GL01 und GL02 sind keine unterschiedlichen Modelle.

### Grenzen und Ergänzungsnutzen

Historic-Decoder verwendet HF aggregation first, Warnung „Tokenizer does not support real words, using fallback heuristic“. Beispiele: `Berlin)`, `Olga Desmond,` statt Namenskern, längere Spans über Zeilen/Semikolon. Relaxed F1 breit 76.3 statt 44.0, kein Beweis für schlechte Modellrepräsentation. Als rein diagnostische, nachträglich definierte Sensitivität: am Rand Zeichen ,.;:!?)]" bzw. ([“" entfernen, unveränderte Klassen und innere Texte, FP32-Feld F1 breit steigt auf 63.6 (185/267 exakte Treffer); nicht als reguläres Ergebnis, nicht für Produktivregel übernehmen ohne Prüfung (Abkürzungen und Originalschreibweise!). Nativen Flair-Export des identischen Historic-Modells oder Autoren-Decoder als eigenständigen, vorab festgelegten Grenzvergleich prüfen, falls dieser Kandidat weitergeführt wird.

FP32/INT8 identische Revision. Jaccard über alle nativen Spans inklusive MISC (kein Referenzmaß): Feld 296/300=98.67%; Kontext128 278/282=98.58%; lang 257/267=96.25%. Identische aggregierte Feld-F1. INT8 benötigt 1.64× gemessene Gesamtinferenzzeit und 1.52× Peak RSS. Quantisierung auf diesem CPU-Pfad daher kein Vorteil; keine Generalisierung auf GPU/andere Hosts. Schwellen-Sensitivität breit Feld: Historic FP32 native/0.5/0.7/0.9=44.0/43.5/43.7/43.5; Flair 75.0/75.0/75.2/75.3, kein erheblicher Gewinn; Schwellen nicht kalibriert und kein Optimieren auf TOP10. SBB ohne native Konfidenz, keine Erfindung.

Ergänzung gegenüber GL02 en_labels Feld (breit, 254/438 exakte Referenztreffer, F1 67.5): Flair +14 bisher nicht gematchte Referenzspans, SBB +14, Historic +10; Jaccard 0.448/0.412/0.220. Unselektierte Union mit Flair 268/496 (F1 66.1), mit SBB 268/498 (65.9), mit Historic 264/578 (59.1). Recall steigt, Precision/F1 sinken; keine naive Union. Gegen Multi21 en_labels Feld zusätzl. Referenzspans Flair 26, SBB 23, Historic 18; gegen GL05 47/45/35. Bestätigungs- oder Kandidatenpfad je Klasse + gezielter Review sinnvoller als alle Treffer vereinigen. Beispiele aus Prüfung: SBB Orts-/Personverwechslungen und isolierte Titel; Flair fragmentierte Firmennamen; beide erkennen Straßen als LOC; AjMC zerlegt Namen und vermischt LOC/PERS. Prüfer muss tatsächlichen Originalkontext und Normdaten später berücksichtigen.

## Technische Durchführung und Reparaturen

- Hash-identische Historic-Revisionsbindung `d164b182346abadef152e09d67a209c95ef797c7`, FP32 safetensors HF 4.51.3 Torch 2.8 CPU. INT8 publiziertes Q8-ONNX; ORT 1.22.1 scheiterte MatMulNBits 8bit unpacked; aktualisiert auf ORT 1.32.0, Optimum 1.27.0, Smoke und alle Arme bestanden.
- Flair `4b459fadcf6237ca0b9ecc8a1c4a852aa781a3c6` und AjMC `7c38a81db090d1025be08d41855e0ee64fa1d908`, Flair 0.15.1. Erster Lauf API-Fehler tag_dictionary statt label_dictionary; zweiter rekonstruierte Sätze nicht exakt am Original ausrichtbar. Reparatur nimmt native Segtok-Tokens, monotone exakte Textsuche und Tokenindex-Spans statt rekonstruierter Satzstrings; bei zu langen Sätzen tokenbewusste Teilung, native Kontextverkettung nur innerhalb desselben Inputs. Beide vollständig.
- SBB `275b15bb082a443701a3752311849988d8880034`: Original-HF-Gewicht SHA256 `9c46270bed10224037fbc3b15f9e7fad4ecb44d93e10dd0a5d666551678fccfb` exakt in offizieller Zenodo-Archivvariante `data/konvens2019/build-on-all-german-de-finetuned/bert-sbb-de-finetuned` gefunden. Archiv MD5 f63166f2ed1bda87f009ff0e443fe802, record 18634575. Nicht die Standardvariante 1 der ursprünglichen Config, sondern die anhand des HF-Hashes verifizierte Variante (im lokalen Single-Model-Config unter id=1). Vokabular aus identischer HF-Revision SHA256 `fe0fda7c425b48c516fc8f160d594c8022a0808447475c1a7c6d6479763f310c`; Archivvokabular nicht als reguläre Datei extrahiert. Upstream commit `42e3834f799e27ac41a44e04cf1d331501cdf154`. Native Flask test_client, BIO, ohne Score; eigene BertTokenizer-Implementierung, Torch 2.6.0 CPU, Python 3.11. Fehler: uv cwd unter /root für nobody nicht lesbar; cwd auf Datenvolume; native Torch-Pin statt 2.8; HF-Originalvokabular; nicht vorhandene Transformers-Dependency durch native Tokenizer-/Paketlogik ersetzt. SoMaJo Deprecation-Warnungen kein Abbruch.
- Offline-Inferenz per systemd PrivateNetwork, nobody, ProtectHome, ProtectSystem; ausschließlich separater Volume-Pfad, keine DB-Zugriffe, kein Netcup/Apex. Inkompatible unvollständige Run-Manifeste/Checkpoints archiviert, erfolgreiche Arme unverändert wiederverwendet. Initiales AIO enthält Fehler und ist nicht die endgültige lauffähige Fassung; tatsächlich ausgeführte Reparaturen im Chat/Log dokumentiert. Vollständiger endgültiger Host-Runner/Code-Snapshot noch nicht zurückexportiert, daher keine behauptete bitgenaue Reproduzierbarkeit allein aus dem ursprünglichen AIO. Run-Manifeste enthalten tatsächliche Script-/Schema-Hashes je Arm; finaler Hostcode sollte mit neuem Archiv separat gesichert werden. Die zuletzt wiederholten Setup-Logs wurden überschrieben (teilweise leer), historischer Gesamt-/Repair-/SBB-Log sowie Paketstände erhalten. Modelllizenzen vor Produktivnutzung prüfen (insb. Flair).
  
## Nächster Schritt

DICT01 (Ansatz 1): Aho-Corasick aus vorab eingegrenztem Namensraum; zunächst Berliner Straßen und kuratierte/korpusnahe Namen/Aliasse, dann kontrollierte GND-Suchräume aus vorhandenen OpenSearch-Indizes, keine ungefilterte Millionen-Namen-Volltextanfrage pro Wort. GND/GeoNames-ID-bindende Validierung bleibt später bei 2.1/2.3; Wörterbuchtreffer sind Kandidaten, keine bestätigte Identität. Gleiche TOP10 und Zeichenoffsets; genaue und normierte Varianten separat, fuzzy optional nur auf vorgefilterte Kandidaten, Mehrdeutigkeit erhalten. Danach generatives LLM01 (Ansatz 4) und HeidelTime-Vergleich für Zeit in Freitext. Gemeinsames unabhängiges Review/Gold auf größerer, geschichteter Stichprobe vor Produktionsentscheidung; die gleichen vier Philosophien gelten perspektivisch 2.4b/c. Vorläufige Kandidaten: GLiNER2 Kern+offenes Schema, Flair Ort/Persons, SBB Persons (schneller als Flair), Multi21 als alternativer Schema-Arm, Spezialklassen bleiben offen. Keine automatische DB-Änderung.
