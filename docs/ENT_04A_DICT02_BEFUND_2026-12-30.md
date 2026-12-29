# ENT_04A DICT02 – Befund 30.12.2026

## Entscheidung und technische Abnahme

**COMPLETE, vier von vier Indizes, keine gemeldeten Fehler.** Der ursprünglich gemeinte Ansatz 1 (vollständige GND-Namensräume → Aho-Corasick → gezielte OpenSearch-Nachschläge) wurde damit auf dem regulären Hetzner-CPU-Server umgesetzt. Kein Netcup-/GPU-Einsatz, keine Berlin-Vorauswahl, keine GND-Identitätsentscheidung. Sachbegriffe sind ein eigener explorativer Arm, nicht Teil der Person-/Ort-/Organisations-Metrik. DICT01 mit lokalen und Straßenkatalogen bleibt eigenständiger Vergleich.

- Eingefrorene TOP10 / 19 Felder; Eingabe-SHA256 `9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add`.
- Ergebnisarchiv 1.938.725 Bytes, SHA256 `9a3c79f2cae341bce3cf66074572ed3d9fd93afe39cfc011910b64518389a45b`, 24 Dateien, CRC-Prüfung bestanden.
- Run-Manifest Script SHA256 `8dfcd9571212f6eace22e4d52fe5689491d06cf5d375b00a2726cf3a69c172ec`; Helpers `af3b7abe6c4ac7516c270497dcb793698be31b98ab8076901c680a8bff876de8`; beide stimmen mit ursprünglichem AIO-Code überein. pyahocorasick 2.3.1; 5/5 Hosttests, Eingabegate bestanden.
- status.json COMPLETE, alle vier snapshot.json-Dokumentzahlen passen zu den Summary-Zahlen und den tatsächlichen EXPORT/SCAN COMPLETE-Logzeilen. Alle 4.138 Positionsdatensätze stimmen auf Unicode-Offset-Ebene exakt mit dem Originaltext überein; keine doppelten Spans innerhalb desselben Index. Je Index identische Kandidatenschlüsselmenge in mentions, witnesses und lookups, Zeilenzahlen und Zahl verschiedener Dokument-IDs geprüft. Die eigentlichen großen Katalog-Snapshotdateien sind nicht im ZIP, deren Inhaltschecksummen können deshalb hier nicht unabhängig nachgerechnet werden. Das Archivlog endet vor dem abschließenden RESULT-Print, da es vor dem Print gepackt wird; Status und vier COMPLETE-Logzeilen liegen vor.

## 1. Technisches Ergebnis

| Index | Dokumente (alle mit Namen) | Varianteninsertionen | Fundstellen | Kandidatenschlüssel | Zeugenzeilen | Export s | Scan s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Personen | 6.565.292 | 25.676.274 | 1.124 | 314 | 2.300 | 512,05 | 325,41 |
| Organisationen | 1.573.108 | 3.855.117 | 912 | 172 | 300 | 159,28 | 134,28 |
| Orte | 334.696 | 677.178 | 359 | 91 | 106 | 31,61 | 9,34 |
| Sachbegriffe | 207.505 | 424.878 | 1.743 | 506 | 537 | 16,02 | 3,82 |
| **Summe** | **8.680.601** | **30.633.447** | **4.138** | **1.083** | **3.243** | **718,96** | **472,85** |

Namensvarianteninsertionen sind keine global eindeutigen Namen. Summe der je Teilautomat unterschiedlichen Schlüssel: 29.515.839, ebenfalls nicht global dedupliziert. Fundstellen sind nach Index/Objekt/Feld/Position getrennt; typübergreifend 2.799 unterschiedliche Positionen; 1.055 davon in mehreren Indizes, 446 mehrfach innerhalb der drei NER-Indizes. 367,3 MiB maximaler gemeldeter Prozess-RSS (kumulativer Peak des Python-Prozesses, nicht RAM des OpenSearch-Dienstes). Export + Scan 1.191,81 s = 19,86 min; zusätzlich Lookup/Verwaltung/ZIP. ZIP-interne Manifest-/Status-Zeitstempel ungefähr 23 Minuten Abstand, keine exakte Ende-zu-Ende-Stoppuhr. Exportaufwand nicht auf zehn Texte pro späterem Batch umlegen; Snapshot ist wiederverwendbar. Die 50.000er Teilautomaten waren speicherschonend; sie wurden hier einmal pro Teil des gesamten Kataloges aufgebaut. Bei Produktion neu messen, wie sich viele Textobjekte pro Automat amortisieren und ob persistent gespeicherte Automaten sinnvoll sind.

### OpenSearch erst nach dem Automaten

| Index | Schlüssel | Mehrdeutige Schlüssel (>1 Snapshot-Dokument) | Fundstellen mit mehreren Dokumenten | Lexikalisches Total=0 | Keine exakte normalisierte Variante im Top-50-Preview | Lexikalischer Preview gekappt | ID-Preview gekappt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Personen | 314 | 184 | 662 | 36 | 119 | 211 | 7 |
| Organisationen | 172 | 45 | 301 | 7 | 64 | 105 | 0 |
| Orte | 91 | 11 | 52 | 5 | 15 | 26 | 0 |
| Sachbegriffe | 506 | 25 | 258 | 54 | 71 | 91 | 0 |
| Gesamt | 1.083 | 265 | 1.273 | 102 | 269 | 433 | 7 |

Pro Indexschlüssel ein lexikalischer und ein ID-Nachschlag (2.166 Suchrequests, keine Suche jedes Texttokens). Bei allen 1.083 ID-Nachschlägen wurden die angeforderten Preview-Dokumentzahlen erreicht und mindestens ein Treffer hat die exakte normalisierte Variante. Die 269 lexikalischen Previews ohne exakt normalisierten Zeugen sind **kein Nachweis fehlender Katalogeinträge**: Analyzer, Ranking und Top-50-Limit können sie verdecken. Der direkte ID-Weg aus dem Automaten ist daher strukturell besser als nochmal eine freie Namenssuche, wenn die Katalog-ID bereits bekannt ist; Namenssuche kann ergänzen. Auch ein eindeutiger Katalogzeuge belegt keine Identität im Text. Einzelne Personennamen besitzen bis zu 219 Snapshot-Dokumentzeugen. Keine automatisierte Normdaten-ID-Freigabe.

## 2. Vergleich mit DICT01 und explorativer Referenz

Basis: bekannte TOP10-LLM-Vorannotation v01, SHA256 `46031872fabd52a8c5fd97fcfe52844d29949e64da773cb555231f5705097690` (525 typisierte Referenzspans einschließlich Nested-/Markenlage, **nicht menschlich validierter Goldstandard**). Für diesen Vergleich 315 deduplizierte Referenzspans auf Grobklassen PER=PERSON, ORG=ORGANISATION/UNTERNEHMEN, LOC=ORT/BAUWERK/STRASSE_PLATZ/ADRESSE. Keine Aussage über feine Typgrenzen, Identitäten oder Produktqualität. Exact heißt identische Objekt-ID, Feld, Start, Ende und Grobklasse. DICT01 nur drei entsprechenden GND-Arme mit normalisierten Aliasen (kein lokaler/ Straßenarm). DICT02 verändert sowohl den Katalogumfang als auch die Schlüsselregeln: keine Vorfilter, keine freihändige Semikolonzerlegung, andere Alias-/Variantenbehandlung. Unterschied nicht ausschließlich der geografischen Erweiterung zurechnen.

| Typ | Referenz | DICT01 Fundstellen / exakt | DICT02 Fundstellen / exakt | DICT02 Referenz-Präzision | DICT02 Referenz-Recall | DICT02 F1 |
|---|---:|---:|---:|---:|---:|---:|
| PER | 104 | 9 / 5 | 1.124 / 81 | 7,21 % | 77,88 % | 13,19 % |
| ORG | 51 | 33 / 7 | 912 / 16 | 1,75 % | 31,37 % | 3,32 % |
| LOC | 160 | 158 / 79 | 359 / 79 | 22,01 % | 49,38 % | 30,44 % |
| Gesamt | 315 | 200 / 91 | 2.395 / 176 | 7,35 % | 55,87 % | 12,99 % |

DICT01 (diese drei Arme): 45,50 % Präzision / 28,89 % Recall / 35,34 % F1. DICT02 erfasst alle 9 alten Personenspans, alle 158 alten Ortsspans und 28 von 33 alten Organisationsspans. Die fünf fehlenden Organisationsspans waren 'Berlin)' (3) und 'London' (2); nicht einer davon war ein Referenz-ORG-Match. Schlüsselregeln differieren, konkrete Ursache je Alias nicht isoliert. 85 zusätzliche exakte Referenzspans (76 PER, 9 ORG), aber 2.195 zusätzliche Rohfundstellen netto. Insbesondere Voll-Personenindex liefert echte neue Namenskandidaten. Voll-Ortsindex bringt gegenüber bereits vollständigem DICT01-Ortsbestand **keinen zusätzlichen exakten Referenzspan**.

Für eine realistischere Komplementarität: GL02 en_labels Field (Score >=0,5) plus Flair Large Field liefern zusammen 413 typisierte Fundstellen, 261/315 Referenzspans (82,86 %). DICT02 ergänzt 20 (13 PER, 4 ORG, 3 LOC) auf 281/315 (89,21 %), naive Vereinigung produziert jedoch 2.623 Spans, Referenz-F1 fällt von 71,70 auf 19,13 %. Breiter Vergleich der verfügbaren Field-Arme GL02–05/GL25 (Scores >=0,5), BERT01 (alle fünf Ausführungsarme), LLM01 Gemma/Qwen (nur validierte Field-Spans), jeweils Grobklassen: Modellunion 1.020 Spans und 300/315 Referenzmatches; DICT02 liefert dazu **7 weitere** (5 PER, 2 ORG, 0 LOC). Das ist ausdrücklich keine Empfehlung, alle Modelle produktiv auszuführen. GL01 nicht in dieser Union; keine Prüfung außerhalb TOP10 und keine Messung der Identitätsrichtigkeit.

## 3. Rauschen und Möglichkeiten einer gezielten Nachfilterung

- Einwortspans: Personen 1.030/1.124, Organisationen 895/912, Orte 356/359, Sachbegriffe 1.734/1.743. Personen u.a. 'in', 'von', 'ein', 'cm', '.'; Organisationen 'der', 'mit', 'von', 'das'; Orte 'die', 'wird', 'eine'. Auch Sachbegriffsindex enthält häufige Funktionswörter. Diese Treffer sind formal richtige Katalogmatchs, aber in diesen Textkontexten offensichtlich keine sinnvollen Named Entities. Darüber hinaus existieren mehrdeutige Katalogtypen und überlappende Teilnamen. Nicht jede Abweichung von der Vorannotation ist jedoch ein falscher Treffer.
- Längere Namensformen sind als erster Heuristik-Test vielversprechend. Post-hoc ohne neue Inferenz auf denselben Fundstellen, nicht als validierte Optimierung:

| Filter / Klasse | Fundstellen | Exakte Referenzmatches | Präzision | Recall |
|---|---:|---:|---:|---:|
| Personen ≥2 whitespace-getrennte Wörter | 94 | 55 | 58,51 % | 52,88 % |
| Personen ≥4 alphabetische Zeichen | 556 | 81 | 14,57 % | 77,88 % |
| Personen mehrwortig ODER literal_preferred | 502 | 75 | 14,94 % | 72,12 % |
| Organisationen Mehrwort | 17 | 10 | 58,82 % | 19,61 % |
| Orte literal_preferred | 115 | 65 | 56,52 % | 40,62 % |
| Orte Mehrwort | 3 | 2 | 66,67 % | 1,25 % |

Mehrwortpflicht entfernt bei Personen 26 der bisher 81 Referenzmatches; Mindestlänge allein lässt starkes Rauschen. Daher keine pauschale Übertragung auf alle Klassen. Primär-/Aliasstatus, Tokenstruktur, Namenslänge, Frequenz-/Stopwortsignale (inkl. Maßeinheiten/Sonderzeichen), Kontext und Feldtyp getrennt bewerten; Einwortnamen, Abkürzungen und Nachnamen nicht pauschal verwerfen. Historische Berliner Straßenaliasse bleiben eigener kuratierter Weg aus DICT01. Sachbegriffe separat gegen kuratorisch geeignete Referenz annotieren, keine NER-F1 behaupten.

## 4. Schlussfolgerung und nächste Schritte

DICT02 beantwortet die Architekturfrage positiv: der vollständige, nicht geografisch beschnittene Namenskatalog lässt sich auf dem vorhandenen Hetzner-System mit begrenztem Prozessspeicher scannen und sinnvoll mit den bereits gespeicherten IDs an OpenSearch anbinden. Indexvollständigkeit ist nicht Textpräzision. Das Verfahren ist vor allem Kandidatengenerator, nicht autonomer NER-Entscheider. Normentitäten aus eindeutigen Originalfeldern/IDs weiterhin getrennt behandeln (2.1/2.3). Für 2.4a/b/c denselben methodischen Kern behalten, später domänenspezifisch kalibrieren.

**Empfehlung, noch kein durch Sebastian freigegebener Folgeversuch:** kein erneuter teurer GND-Vollscan für einfache Filter. Vorliegende DICT02-Spans, Zeugen- und Lookup-Dateien für einen offline DICT-Filter-/Fusionstest in COMP01/FUSE01 nutzen: uneingeschränkter Rohpool als Baseline, Mehrwort-/Frequenz-/Typ-/Feld-/Modell-Übereinstimmungs-Gates und gezielte Prüfung zusätzlicher Kandidaten. Direkte verifizierte IDs als Lookup-Route; mehrdeutige Kandidaten in späteres Entity Linking. Kein Lookup für eindeutig abgelehnte Rohkandidaten im produktiven Weg. Produktivmodell, Filtergrenzen und Erkennungsqualität erst nach unabhängiger Annotation und Vergleich entscheiden. Separate Sachbegriffsaufgabe nicht mit NER vermischen. NuExtract-Hostresultat, GL-Klassengruppen/HeidelTime-Freitext nach Reviewplanung weiterhin getrennt offen.

Keine DB- oder Indexschreiboperation aus dem Benchmarkcode (abgesehen von temporärem Scroll-Kontext); vollständige dünne Snapshotdateien und Rohbefunde bleiben auf Hetzner. Kein Upload der Museumsrohtexte oder GND-Daten ins öffentliche GitHub-Repo; hier ausschließlich Methoden, aggregierte Befunde und beispielhafte generische Fehlertreffer.
