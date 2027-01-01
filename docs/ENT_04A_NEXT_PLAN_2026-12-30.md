# ENT_04A – R2/DICT03-Befund und nächste Versuchsserie (30.12.2026)

> **Historisches Dokument.** Die Folgepakete sind inzwischen abgeschlossen, SILVER100 ist aufgebaut und die ersten lokalen Volläufe laufen. Für Anschlussarbeiten gilt der [konsolidierte Arbeitsstand 01.01.2027](ENT_STATUS_2027-01-01.md); keine neue TOP10-Modellrunde oder menschliche Goldabnahme aus diesem alten Plan ableiten.

## Entscheid und Abgrenzung
Sebastians Reihenfolge: GL06, DICT03, TIME01, COMP01, FUSE01, CASC01 abschließen, **danach** gemeinsame Zweit-/Drittmeinung Gemini/Claude, anschließend unabhängige Goldreferenz und erst dann Entscheidung/Abnahme vor Vollauf. Keine neue Modellrunde, kein LLM02. 2.4a bleibt die enge museumsseitige Datenbasis; 2.4b/c folgen separat. Keine produktiven Datenbankänderungen, keine GND-Identitätsbehauptung aus einem Span.

## R2 vollständig abgearbeitet; Qualität nicht bestanden
Archiv ENT_04A_NUEXTRACT_R2_Ergebnisse.zip SHA256 edf4e1c81ab36599a07cc10eb5ddc28864e93a239022e09fd33280dfabe9fa9e. CRC bestanden, eingefrorene TOP10 und 525 Referenzspans (315 aggregierte Kernspans), die Referenz ist LLM-gestützter Proxy, kein Gold. Native Template-Reparatur ermöglicht Inferenz (direkter Renderer); 240 Calls erfasst, 230 ok, 10 truncated (1 Feld, 7 Kontext, 2 Klassengruppen). Laufzeit 12.750 s, 3 h 32 min 30 s. COMPLETE heißt technisch abgearbeitet, nicht fehlerfrei. 

| Feld-arm | gültige deduplizierte Vorhersagen | exakte Matches | Exact F1 | Sekunden / 10 Objekte |
|---|---:|---:|---:|---:|
| Gemma 4 12B | 456 | 343 | 69,93 % | 6453,2 |
| Qwen 3.5 9B | 434 | 299 | 62,36 % | 5693,3 |
| NuExtract 3 | 618 | 331 | 57,92 % | 3537,9 |

NuExtract Feld: P 53,56 %, R 63,05 %, relaxed F1 61,24 %, aggregierter Kern F1 63,82 %. Objektkontext: 133 Vorhersagen, 11 Matches, F1 3,34 %. Klassengruppen: 978/50, F1 6,65 %. Trunkierung sowie Fehlzuordnung und Typ-Mehrfachausgaben sind relevante Fehler, kein Ranking für andere Aufgaben. 52 zusätzliche exakte Referenzmatches gegenüber GL02 en_labels Feld .5 allein; nicht 52 gegenüber der gesamten Union. Marke 3/7, Gemma 1/7, Qwen 0; hohe Rauschrate, kein pauschaler Spezialklassensieg. Konsequenz: Gemma für selektive CASC (Feld), NuExtract bleibt in COMP, kein weiterer Extraktor-Retest jetzt.

## DICT02 → DICT03 offline erledigt, kein erneuter Vollscan
DICT02: vier vollständige lokale GND-Indizes, 8.680.601 Dokumente, 30,63 Mio. Varianteninsertionen, 4.138 Fundstellen (alle vier), ca. 20 min, 367,3 MiB Python-Peak-RSS. DICT03 auf tatsächlichem Resultat lokal ausgeführt. Kriterien heuristisch vorläufig: raw, nontrivial, multiword, character4, typed, literal_preferred, typed_strict. Sachbegriffe separat.

| Filter | Kandidaten (Kern dedupliziert) | Matches / 315 | P | R | F1 |
|---|---:|---:|---:|---:|---:|
| raw | 2395 | 176 | 7,35 % | 55,87 % | 12,99 % |
| nontrivial | 1044 | 176 | 16,86 % | 55,87 % | 25,90 % |
| typed | 883 | 176 | 19,93 % | 55,87 % | 29,38 % |
| typed_strict | 610 | 156 | 25,57 % | 49,52 % | 33,73 % |
| multiword | 114 | 67 | 58,77 % | 21,27 % | 31,24 % |
| character4 | 942 | 172 | 18,26 % | 54,60 % | 27,37 % |
| literal_preferred | 660 | 93 | 14,09 % | 29,52 % | 19,08 % |

typed als Recall-orientierter Kandidatenarm, nicht als fertiger NER-Pfad. Keine Identitätsentscheidung oder erneute OpenSearch-Anfrage. Street-/historische Alias-Spezialisierung und Domänen-Finetuning bleiben spätere Optionen, wenn nach Gold noch echte Lücken bestehen.

## Pakete und Abhängigkeiten
- Hetzner: GL06 GLiNER2 fester Checkpoint/Runtime, alle 13 Labels vs vier Gruppen vs Einzelklassen, Score 0.3–0.9 Sweep offline; Sauerkraut alle vs BAUWERK allein. Gleiche Feldfenster. Keine neuen Modell-Downloads, blockiert bei fehlendem Cache.
- TIME01: acht beschreibende Felder; native HeidelTime German Narratives NO POS vs Regex vs GL06 ZEIT; exakte Originalpositionen, keine Datumsnormalisierung oder angenommene historisch richtige DCT. XML-Quellentreue fail-closed.
- DICT03: identische Offline-Filter aus vorhandenem DICT02-Archiv, reproduzierbar im Hostpaket.
- COMP01/FUSE01: offline nach erfolgreichem Hetzner-Export; exakte und Relaxed Treffer, Kernklassen, Komplementarität/unique matches, Schwellensweep, Fusionshypothesen (Baseline, Gruppen, Union, Konsens, Baseline+Konsens). BERT-native grobe Klassen separat, kein willkürliches Spezialklassen-Relabeling; gemeinsame Kern-Union inkl. BERT und retrospektiv Gemma. Keine Entscheidung anhand TOP10 allein.
- CASC01: maximal 40 nach festem referenzunabhängigem Dissens-/Spezialklassen-/Längen-Router priorisierte Felder (bis 80 Inferenzaufrufe), Gemma 4 12B bestehendes GGUF und llama.cpp Wrapper/12 Threads, gemeinsamer Lock, erzwungenes JSON-Schema. Judge (IDs bestehender exakter Kandidaten) vs unabhängige Nachsuche vs kombiniert. Kosten-/Qualitätskurve 0/10/25/50/100 % des priorisierten Feldpools, nicht Gesamtobjektpopulation. Kein Gold im Jobplan. BERT-only coarse-Spans werden nicht als feine Klassen geraten, daher dienen BERT-Treffer im feinen Kaskadenarm als Stütze, nicht als unklassifizierte neue Kandidaten. 
- Nach Ausführung: Gemini und Claude erhalten kompletten Stand inklusive Fehler, Klassen, Kosten, Schwellen und Komplementarität. GOLD-Protokoll gemeinsam festlegen: verblindete Teilstichprobe, explizite Spans/Typen und unabhängige menschliche Schlussprüfung; repräsentative geschichtete Stichprobe getrennt von TOP10-Entwicklung. Vollauf erst nach Entscheidung, zunächst Pilotbestandsvalidierung und Skalierungsplan.

## Lieferung
Code-only, keine Objekttexte, Referenz oder Kandidaten im Repo-Delivery-Branch. 
- Hetzner ZIP SHA256 c27a2b55d539ae36cde3d05e03495cfae04efb437dd361e5a2db955ac5a89dc0, commit 5581831d1de88cbeb061286dd0d7039acb481cee.
- Netcup ZIP SHA256 6a579e5af6a1a99ce236c97affb1e503458410fa19aac63942f0bae27dbfef63, commit 3c5b9d27771796a8d56e2c708322fa24ffbd8471.
- 6+3 Unit-Tests, Bash-Syntax, Python-Kompilation bestanden. DICT03 auf echten Daten ausgeführt. Offline COMP/FUSE als Integrations-Smoke mit echten Altarchiven und simulierten GL06/TIME-Ausgaben geprüft; **keine echten GL06/TIME/FUSE/CASC Befunde vorhanden**. Modellinferenz und Hostabhängigkeiten erst auf Zielserver nachgewiesen. Netcup wartet auf privaten CASC01_jobs.json aus COMP/FUSE.
