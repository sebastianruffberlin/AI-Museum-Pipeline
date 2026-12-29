# ENT_04A / LLM01 – Befund R1 (29.12.2026)

**Entwicklungsbefund, kein Goldstandard und keine Produktionsfreigabe.** Beide allgemeinen Modelle vollständig registriert (Gemma 240/240 ohne Outputfehler, Qwen 240/240 mit zwei Trunkierungen). NuExtract3 vor Inferenz am nativen Render-Gate gestoppt; R2 offen.

## Provenienz und Bewertungsmethode

Ergebnisarchiv SHA256 b23061c43b19cbcbde9ad62a90b4f58345671ff4dd006cb032d18f322d783a1f; TOP10 SHA 9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add; Referenz SHA 46031872fabd52a8c5fd97fcfe52844d29949e64da773cb555231f5705097690. 525 eindeutige typisierte Spans (461 primär/57 nested/7 Marken). Alle akzeptierten Spans gegen Originaltext verifiziert, alle 240 Jobkeys pro Modell eindeutig. 19 Felder × 10; 10 Objektkontexte; 40 Klassengruppen. Exact: Objekt/Feld/Start/Ende/Typ; relaxed: typgleich, IoU ≥ .5, maximales 1:1-Matching. Mikro-P/R/F1, kein Gold; Fehler zählen gegen vollständige Referenz, kein Weglassen schwieriger Jobs. Klassengruppen zusammengeführt. Core breit: ORG+UNTERNEHMEN, LOC+STRASSE_PLATZ+ADRESSE+BAUWERK, PERSON (315 deduplizierte Referenzspans).

## Gesamtvergleich

| Modell/Arm | Kandidaten | Ref.-Matches | P % | R % | Exact F1 % | Relaxed F1 % | Core breit F1 % | Laufzeit s | s/Objekt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gemma4_12b/field | 456 | 343 | 75.22 | 65.33 | 69.93 | 73.8 | 71.55 | 6453.2 | 645.3 |
| gemma4_12b/context | 237 | 186 | 78.48 | 35.43 | 48.82 | 51.18 | 46.36 | 2122.4 | 212.2 |
| gemma4_12b/classes | 331 | 230 | 69.49 | 43.81 | 53.74 | 55.84 | 53.5 | 3027.9 | 302.8 |
| qwen35_9b/field | 434 | 299 | 68.89 | 56.95 | 62.36 | 65.69 | 66.07 | 5693.3 | 569.3 |
| qwen35_9b/context | 244 | 168 | 68.85 | 32.0 | 43.69 | 45.51 | 40.67 | 2096.6 | 209.7 |
| qwen35_9b/classes | 210 | 104 | 49.52 | 19.81 | 28.3 | 30.2 | 26.7 | 2264.9 | 226.5 |

Gemma Feld 69,93% liegt knapp über bisherigem GLiNER2-best-of 68,91%, aber ohne unabhängigen Test ist kein Qualitätsvorsprung belegt. GL02 en_labels Feld bei fester Schwelle .5: 624 / 369, P 59,13%, R 70,29%, F1 64,23%. Gemma Feld hat höhere Referenzprecision, aber niedrigeren Recall. Kontext- und Klassengruppen sind bei beiden LLMs funktional wesentlich schlechter als Einzelfelder, entgegen der Hypothese aus dem Review. Laufzeit (Inferenz ohne Modellstart) Gemma 11.603,5 s ≈ 3,22 h, Qwen 10.054,9 s ≈ 2,79 h. 12 Threads, EPYC, llama.cpp 10298 (15586e2d7), ctx 12288, Q4_0 vs Q4_K_M; keine isolierte Quantisierungsstudie. Bei 300k Objekten und gleicher TOP10-Kostenstruktur würde Gemma Feld ca. 5,60 serielle Jahre dauern (nur grobe Oberlast-Szenarioextrapolation, TOP10 besonders lang). Kontext ist schneller, aber nicht ausreichend gut.

## Feldarm je Klasse (P/R/F1 und Referenzmatches)

| Klasse | Gemma P/R/F1 | Gemma Matches | Qwen P/R/F1 | Qwen Matches |
|---|---|---:|---|---:|
| ADRESSE | 75.0 / 75.0 / 75.0 | 3 | 50.0 / 50.0 / 50.0 | 2 |
| BAUWERK | 67.57 / 59.52 / 63.29 | 25 | 66.67 / 57.14 / 61.54 | 24 |
| EREIGNIS | 57.14 / 36.36 / 44.44 | 4 | 57.14 / 36.36 / 44.44 | 4 |
| MARKE | 25.0 / 14.29 / 18.18 | 1 | 0.0 / 0.0 / 0.0 | 0 |
| ORGANISATION | 62.5 / 41.67 / 50.0 | 15 | 65.22 / 41.67 / 50.85 | 15 |
| ORT | 82.5 / 80.49 / 81.48 | 66 | 70.59 / 58.54 / 64.0 | 48 |
| PERSON | 85.0 / 65.38 / 73.91 | 68 | 69.47 / 63.46 / 66.33 | 66 |
| PRODUKT | 9.52 / 22.22 / 13.33 | 2 | 4.76 / 11.11 / 6.67 | 1 |
| STRASSE_PLATZ | 75.0 / 56.25 / 64.29 | 18 | 75.0 / 46.88 / 57.69 | 15 |
| UNTERNEHMEN | 70.0 / 46.67 / 56.0 | 7 | 66.67 / 26.67 / 38.1 | 4 |
| VERANSTALTUNG | 25.0 / 36.36 / 29.63 | 4 | 38.46 / 45.45 / 41.67 | 5 |
| WERK | 61.54 / 50.0 / 55.17 | 8 | 60.0 / 56.25 / 58.06 | 9 |
| ZEIT | 89.71 / 78.21 / 83.56 | 122 | 89.08 / 67.95 / 77.09 | 106 |

Gemma besonders ZEIT, ORT, PERSON; Qwen Werk/Veranstaltung etwas besser in diesem Feldarm. Marken/Produkte bleiben bei beiden schwach, kein allgemeiner Spezialklassengewinn. Beschreibung+Kontext getrennt (400 Referenzspans): Gemma Feld F1 66,76, Qwen Feld 59,05. Core breit Gemma 71,55 vs Flair 75,0 / GL2 best-of 75,3 aus früherem Befund, keine Evidenz für Ersatz der schnellen Encoder.

## Ausgabequalität und Ursache Kontextverlust

| Modell/Arm | nicht verbatim im ausgegebenen Feld | davon exakt in anderem Feld desselben Objekts | unklare Fundstelle | Duplikate | Trunkierung |
|---|---:|---:|---:|---:|---:|
| gemma4_12b/field | 4 | 0 | 16 | 0 | 0 |
| gemma4_12b/context | 83 | 80 | 14 | 1 | 0 |
| gemma4_12b/classes | 57 | 56 | 23 | 0 | 0 |
| qwen35_9b/field | 6 | 0 | 14 | 0 | 1 |
| qwen35_9b/context | 95 | 84 | 4 | 1 | 1 |
| qwen35_9b/classes | 102 | 97 | 4 | 2 | 0 |

Der Großteil der nicht wörtlichen Kontext-/Gruppen-Ausgaben ist im selben Objekt in einem anderen Feld auffindbar: Feldzuordnung ist ein zentraler Fehler, nicht automatisch Halluzination. Andere Felder können auch Wiederholungen enthalten; deshalb nicht automatisch reparieren. Qwen Trunkierungen: II 74/75 D Kontext (6144 Outputtokens) und G 1288 Beschreibung (3072). Kein Teiloutput als Treffer akzeptiert. Empfehlung LLM02: separat evaluierter feldbezogener Nachschlag oder gebündelte Felder mit eindeutiger Zuordnung / Feldanker, weniger redundante evidence nur in eindeutigem Fall; niemals Blindkorrektur. Kein Notwendigkeit, weitere generische LLMs nachzuladen.

## Komplementarität (diagnostisch, feste GL02-Schwelle .5)

| Arm | Neue Referenzmatches gegenüber GL02 | Union F1 | Intersection F1 |
|---|---:|---:|---:|
| gemma4_12b/field | 48 | 65.98 | 68.13 |
| gemma4_12b/context | 24 | 65.01 | 46.15 |
| gemma4_12b/classes | 32 | 63.65 | 53.15 |
| qwen35_9b/field | 37 | 63.44 | 63.29 |
| qwen35_9b/context | 16 | 62.86 | 43.87 |
| qwen35_9b/classes | 7 | 60.16 | 30.6 |

Gemma Feld + Qwen Feld: 580 Vorschläge / 371 Referenzmatches, F1 67,15%; 72 nur von Gemma, 28 nur von Qwen korrekt bzgl. Referenz. GL02 + beide Feldarme: 822 / 425 (80,95% Recall, 51,70% Precision, F1 63,10), 56 zusätzliche Referenzmatches vs GL02 allein. GL02+Gemma: 739 / 417, F1 65,98%; Intersection 341/295, Precision 86,51%, Recall 56,19%. Union und Schnitt sind Diagnose, keine Produktionsregel. Potenziell wertvoller selektiver Judge/Nachsuche – noch nicht gemessen. Keine Schwellenwahl auf ungeprüfter Referenz als Produktionsentscheidung.

## NuExtract3 R2

R1 GGUF erfolgreich geladen; Serverversion 10298, erwartete native Template-/Instruction-Marker fehlten bei /apply-template. Keine Inferenz, kein Qualitätsurteil. R1 unverändert archivieren. R2 nur NuExtract, identisches Gewicht SHA 7ee3c0ee9e5699a4391624ae758487f583f73b3242aa4e73dc2bb33e508d703e (Revision 28a1aae6288c5d50bdf999ca2e572240966d669b). Native Text-only structured-Renderung direkt aus Modellprotokoll, keine generische Prompt-Alternative, Diagnose /apply-template, erzwungenes JSON-Schema und gleicher Smoke, 240 unveränderte Jobs, gleiche Align-/Metriklogik. Separater Lauf und Checkpoints. Hersteller: https://huggingface.co/numind/NuExtract3/blob/main/chat_template.jinja und https://huggingface.co/numind/NuExtract3-GGUF. Hersteller empfiehlt non-thinking mit temperature 0.2; für R2 bleibt kontrolliert temperature 0 wie R1. Gewichte und Wrapper weiterverwenden, weder Docker-Upgrade noch Konkurrenzlauf.

## Nächste Schritte

1. NuExtract isoliert nachholen. 2. DICT02 + GL06 abschließen; GOLD50 prüfen, TOP10 bereinigen. 3. COMP01 auf derselben Referenz und unabhängigen Annotation, FUSE01 mit kalibriertem Routing. LLM01-Resultat spricht derzeit für selektive LLM-Nachsuche/Prüfung statt Vollinferenz. Erst messen, welche der zusätzlichen Spans tatsächlich korrekt sind; keine produktive Entscheidung.
