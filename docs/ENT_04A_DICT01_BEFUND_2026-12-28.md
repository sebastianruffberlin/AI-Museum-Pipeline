# ENT_04A DICT01 – Befund (28.12.2026)

## Status und Reproduzierbarkeit
Ansatz 1 (Wörterbuchsuche/Aho-Corasick) auf dem eingefrorenen TOP10-Satz, 19 Felder. R1: vier Scopes komplett, Personenfilter lieferte null; Diagnose: place_of_activity, place_of_birth, place_of_death trotz Mapping ohne indexierte Werte (exists jeweils 0). R2: Personenvorauswahl via match_phrase Berlin ODER Berliner im info-Feld, 63.263 Dokumente. Vier vollständige Scope-Snapshots aus R1 übernommen, geändertes Skript in neuem Laufverzeichnis. Alle fünf Scopes COMPLETE, Exit 0, sieben Unit-Tests einschließlich C-Automat auf Host bestanden. Keine Datenbankänderungen; keine Normdaten-ID-Entscheidung.
- Ergebnis-ZIP SHA256: 2d3fabb665eb4a36fba9dbd8a454869fb074f2ee3ba2e277d5a8139a98fda7f5
- TOP10 SHA256: 9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add
- ENT00 SHA256: de0a47e77636529d5019759146ac183aeb20f398fc6fa9a3fe6eb0ae10b44194
- R2 Skript SHA256: 78cc192b3d48c7aa2e6e951faabe3ab8f091c221be2d36114a0b4b290bd94de3
- pyahocorasick 2.3.1; alle 735 Trefferzeilen aus den 15 Armen auf exakte Originaltextposition geprüft; alle gültig. Nicht mit Goldannotation verwechseln.

## Ergebnisse
| Katalog | Quellzeilen | Literal | normalisierte Hauptnamen | plus Aliasse | Mehrdeutige Aliastreffer | Schlüssel (Alias) | Export s | Build+Tests s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Lokal | 2700 Feldwerte aus 1888 Fremdobjekten | 70 | 73 | 78 | n/a | 651 | 0,04 | 0,18 |
| Berliner Straßen | 15862 | 26 | 26 | 28 | 14 | 19118 | 3,19 | 0,73 |
| GND-Personen Berlin/info | 63263 | 1 | 1 | 9 | 1 | 223925 | 20,56 | 10,52 |
| GND-Organisationen Berlin/location | 42317 | 13 | 14 | 33 | 12 | 103402 | 13,64 | 7,75 |
| GND-Orte | 334696 | 101 | 104 | 158 | 51 | 663673 | 75,67 | 36,95 |
| Rohsumme | | 211 | 218 | 306 | | | | |
| Zusammengeführt nach Objekt/Feld/Span/Typ | | 158 | 162 | 246 | | | | |

Aliasse enthalten auch die Hauptnamen; Rohsumme enthält Doppelzählungen über den lokalen Orts- und GND-Ortskatalog. 735 Rohzeilen über alle Modi. Autosuche über alle 10 Objekte je Scope/Modus schnell: maximal 7,32 s einzelner Modus (GND-Orte normalisierte Aliasse, inklusive Automatenaufbau); maximaler Prozess-Peak-RSS ca. 1,19 GiB. Zeiten sind Scope-Ergebnisse aus R1/R2, nicht Gesamtlaufzeit des neuen R2. Identifikatoren im lokalen Katalog sind Objektquellen, keine Kandidaten-Entitäts-IDs.

## Vergleich zu vorherigen NER-Läufen
Deskriptive Übereinstimmung, keine Accuracy/Precision/Recall. Union der vorhandenen Field-Arme GL01–05 einschließlich GL25 sowie BERT01 (5 Ausführungsarme); ausschließlich validierte Originaltextspans und gemeinsames grobes Schema PERSON/PER, ORGANISATION/UNTERNEHMEN/ORG, ORT/STRASSE_PLATZ/LOC. AKTEUR_UNKLAR nicht als PER gemappt. GL-Union 873 typisierte Spans, BERT-Union 534. Straßen werden zur Vergleichbarkeit hier zu LOC zusammengefasst, keine Aussage über feingranulare Labelgenauigkeit. Zähler beziehen sich auf DICT-Aliaszeilen pro Scope, exakte Spans / mindestens ein überlappender Span gleichen groben Typs. Große Modellunion ist bewusst großzügig, kein unabhängiger Referenzstandard.
| Katalog | N | GL exakt/überlappt | BERT exakt/überlappt | gemeinsam exakt/überlappt |
|---|---:|---:|---:|---:|
| Lokal, nur Orte | 60 | 56/60 | 57/60 | 59/60 |
| Straßen | 28 | 26/28 | 25/26 | 26/28 |
| Personen | 9 | 6/9 | 4/9 | 6/9 |
| Organisationen | 33 | 10/19 | 8/16 | 11/20 |
| Orte | 158 | 82/92 | 84/92 | 88/96 |

Alle Personen- und Straßenspans werden von mindestens einem GL/BERT-Arm überlappt. Kein nachgewiesener zusätzlicher Personen-/Straßen-Recall gegenüber der Union; Mehrwert: direkt nachweisbare kataloggestützte Kandidaten, spezielle Straßenklasse, kontrollierbare Regeln. Organisationen 13 bzw. Orte 62 ohne gleichartigen überlappenden Treffer in beiden Modellfamilien; nicht automatisch korrekte Neufunde.

## Qualitativer Befund
- Straßen: Friedrichstraße, Kemperplatz, Niederwallstraße usw. sinnvoll; zwei Abkürzungen (Friedrichstr., Gneisenaustr.) zusätzlich korrekt. Zwei eindeutig falsche Markt-Spans im wirtschaftlichen Kontext. Gleichnamige Straßen bleiben mehrdeutig. Mapping enthält fruehere_namen, das der dynamische Alias-Resolver in DICT01 nicht erkannt hat (aliases=[]); nicht getestet. Historische Straßenaliasse als besonders sinnvoller Folgeauftrag, vor Verwendung Feldformat und Datierung prüfen.
- Personen: neun Spans auf vier Objekten, sechs davon verschiedene Oberflächen: Martin Hinrich Lichtenstein, Hinrich Lichtenstein, Gottfried Fischer, W. Kirsche, Lehmann, Walter, Anton Friedrich Büsching. Aliasse/Inversion zentral; zwei kürzere Namensspans sind im längeren enthalten, und Gottfried Fischer ist ein Teilname. Walter Lehmann drei GND-Kandidaten. Regionale info-Vorauswahl schließt viele relevante Personen ohne Berlin/ Berliner im Text aus; nicht als vollständiger Personenindex interpretieren.
- Organisationen: nützlich z.B. Kroll-Oper, Winckelmann und Söhne, Sing-Akademie, Gymnasium zum Grauen Kloster; viele Fehl- oder Teiltreffer (Querformat, Dem, Berlin), Quadriga als Skulptur, Atelier als Rollenbestandteil, Kloster als Teilname). Ein malformed Berlin)-Treffer hat 71 IDs, davon max. 50 ausgegeben. Benötigt kontextuelle Typprüfung, qualifizierte Aliasfilter.
- Orte: besonders starke Übererkennung bei Einwortaliassen und Namenshomonymen: Mark als Währung, Marken als Spielsteine, Spielfeld im Spiel, Eine am Satzanfang, Desmond/Lichtenstein/Sellin in Personennamen. Auch literal bereits fehleranfällig. Keine geografische Identifikation ohne Kontext.
- Lokale Rohdaten: guter Ortskatalog, aber AKTEUR_UNKLAR nicht typisiert; vorliegende Rohfeldfehler bleiben sichtbar. Wiederkehrende Berlin-Quellobjekte sind keine Identitätsmehrdeutigkeit.

## Empfehlung (noch kein Produktionsentscheid)
DICT01 als methodischer erster Versuch technisch abgeschlossen. Aho-Corasick ist sehr ressourcenschonend; nicht zum alleinigen allgemeinen NER erklären. Besonders wertvoll als eigener kuratierter Katalogpfad für Straßen, historische Straßennamen, bekannte Entitäten und Validierung von Modellvorschlägen; GND-ID-Auflösung getrennt. Ungefilterten globalen Orts-/Organisationsaliasmatcher nicht produktiv übernehmen. Folgeoption DICT02: historische Straßenaliasse, semantisch/lexikalisch gefilterte Einwortnamen, Namenstruktur, Überlappungsregeln, ggf. getrenntes Fuzzy-Matching; keine pauschale Verschärfung ohne Test. Kein Goldstandard; Stichprobe absichtlich metadatenreich. Größere unabhängige Qualitätsprüfung offen. Nächster noch nicht erprobter methodischer Weg: LLM01 (Ansatz 4); HeidelTime Freitext zusätzlich offen. 2.4a insgesamt offen.
