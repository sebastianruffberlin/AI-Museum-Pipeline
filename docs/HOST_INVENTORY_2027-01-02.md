# Betreiberinventuren 02.01.2027

Netcup 18:23 MEZ, Hetzner 18:29 MEZ. Quelle: private Betreiberberichte HANDOVER_NETCUP_01.json und HANDOVER_HETZNER_01.json; nicht Live-Zugriff des Assistenten. Beide Scans begrenzt (scan_complete=false), keine gemeldeten Scanfehler; 362/273 Artefakte beobachtet. Dateiexistenz ist kein Restore- oder Inhaltsnachweis.

## Betrieb

| Merkmal | Hetzner | Netcup |
|---|---|---|
| CPU sichtbar laut lscpu | 12 vCPU, AMD EPYC-Genoa; ältere 2-vCPU-Angabe nicht als aktueller Messwert verwenden | 16 vCPU AMD EPYC 9645 |
| RAM / verfügbar | 22 / 15 GiB | 62 / 31 GiB |
| Swap | 2 GiB belegt, ca. 8 MiB frei | kein Swap |
| Root-Dateisystem | 96 %, 3,6 G frei | 37 %, 1,3 T frei |
| Datenvolume | 50 %, 143 G frei | Root bietet hinreichend Platz zum Snapshotzeitpunkt |
| Dienste sichtbar | PostgreSQL 16, OpenSearch 3, Qdrant, zwei Neo4j-Container | mehrere separate PostgreSQL-/OpenSearch-Test-/Inventory-Stacks sowie CPU llama.cpp/llama-swap |
| log-Helfer | ausführbarer Pfad ermittelt | ausführbarer Pfad ermittelt |

CPU-Sichtbarkeit ist keine garantierte CPU-Quota. Root-Platz ist ein konkreter Engpass: große Daten auf Datenvolume, vor neuen Jobs Platz prüfen, nicht blind löschen oder Dienste neu starten. Qdrant und QA-Inferenzcontainer meldeten unhealthy, aber Qdrant-Collection-Abfrage gelang und QA-Log wurde noch geschrieben. Keine Ausfallursache daraus ableiten. Kein H100-Live-Nachweis. tmux-Sitzungsnamen allein beweisen keine aktive Arbeit. Keine Änderung an Hosts.

## QA11–16

Run-ID obj_qa11_16_01 nun durch beobachtetes Log, tmux und Laufmanifeste bestätigt. QA05 und QA06 je sechs vollständige Dimensionssummaries mit je zehn Objekten, insgesamt 120/140 Sollaufträge dokumentiert. QA08 (Muse) war zum Snapshot mit aktivem Inferenzprozess und frischem Log plausibel in Arbeit; zwei Dimensionsmanifeste vorhanden, keine vollständigen Summarybelege im begrenzten Scan. Kein Terminalarchiv nachgewiesen; nicht erneut starten. Schema-Smokes nicht separat bestätigt.

| Arm | OK | Review | Truncated | Befunde | Summierte Sekunden |
|---|---:|---:|---:|---:|---:|
| QA05 Qwen3.6 | 48 | 11 | 1 | 18 | 1723,8 |
| QA06 Qwen4 | 58 | 0 | 2 | 32 | 2328,5 |

[Dimensionsdaten](QA11_16_PARTIAL_2027-01-02.json). Kein Qualitätsranking vor fachlicher Sichtung, keine automatische Korrektur. [Modellmanifest](../infra/cpu/reference/netcup-qa-models-2027-01-02.json) enthält alle sechs QA-Arme, acht GGUF-Dateien, Manifesthashes und Vergleich der beobachteten Dateigrößen. Ältere Revisionen teilweise prior-local-run. QA11–16 Runtime: llama.cpp Build 13880, Commit 2836c22f3, Image-ID im Manifest.

## Normdaten und Datenhaltung

Alle sechs OpenSearch-Mapping-Abfragen erfolgreich. Die Spaltenliste enthält Struktur, keine Datensätze:

| Index | beobachtete Top-Level-Felder |
|---|---|
| gnd_personen | `academic_degree`, `affiliation`, `alternate_names`, `birth`, `death`, `gender`, `gnd_id`, `info`, `name_vector`, `place_of_activity`, `place_of_birth`, `place_of_death`, `preferred_name`, `wikidata_url`, `wikipedia_url` |
| gnd_organisationen | `abbreviation`, `alternate_names`, `end`, `gnd_id`, `info`, `location`, `name_vector`, `parent_org`, `preferred_name`, `start`, `wikidata_url`, `wikipedia_url` |
| gnd_orte | `alternate_names`, `architect`, `end`, `geonames_url`, `gnd_id`, `info`, `name_vector`, `parent_region`, `preferred_name`, `start`, `wikidata_url`, `wikipedia_url` |
| gnd_sachbegriffe | `alternate_names`, `broader_generic`, `broader_term`, `def`, `gnd_id`, `preferred_name`, `related_term` |
| berliner_strassen | `bezirk`, `bezirk_nr`, `fruehere_namen`, `kauperts_url`, `laenge_m`, `name`, `name_seit`, `namensherkunft`, `ortsteil`, `plz`, `quellen`, `strnr` |
| berlin_geodaten | `aliases`, `bezirk_alt`, `bezirk_neu`, `name`, `ortsteile`, `plz_west`, `sektor`, `typ`, `zeitraum` |

Personen, Körperschaften und Orte: name_vector 1024, Lucene HNSW, Cosinus. Sachbegriffe im beobachteten Mapping ohne name_vector. Qdrant meldete Collections museum und gnd_sachbegriffe. Keine Aussage über Punktzahlen, vollständige Vektoren oder Graphinhalt. PostgreSQL-Spalteninventur fehlgeschlagen (kein Ergebnis); bestehendes öffentliches Schema und dokumentierte 14 Audit-Relationen bleiben Ausgangspunkt, kein Live-DDL-Nachweis. Neo4j-Container sichtbar, keine Graphschema-Abfrage.

## Wiedergefundene private Artefakte

[Visuelles Artefaktregister](VISUAL_ARTIFACT_REGISTER_2027-01-02.json) enthält beobachtete AIOs und Ergebnisarchive für POSE, HOI, SGG, VFM, SAM-Hybrid/Pilot09. Die zwei POSE-Ergebnisarchive sind vorhanden; ihre Inhalte und Qualitätszahlen noch nicht ausgewertet. RTMW-M bleibt Arbeitswahl. Größere Dateien wurden nicht neu gehasht, daher kein SHA aus Dateigröße ableiten. VFM03 AIO gefunden, Ergebnisarchiv in diesem begrenzten Scan nicht belegt. FINAL01 Ergebnisarchiv auf Hetzner beobachtet (27.175.387 Bytes), früherer SHA bleibt der berichtete Ergebnis-SHA, nicht erneut verifiziert. Private Pfade bleiben in den Originalinventuren.

Nächster Schritt: QA-Abschluss und Archiv abwarten; bei späterer Handover-Arbeit gezielt POSE- und visuelle AIOs/Archive sichern, keine Wiederholung der Rechnungen. Keine zusätzliche Freigabe für 2.4c, Linking, neue Modellläufe oder DB-Schreibzugriff.
