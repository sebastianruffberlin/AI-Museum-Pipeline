# ENT_04A / POST01 – GND-Evidenzabgleich (01.01.2027)

> **Historischer, lokal getesteter Stand; kein aktueller Runauftrag (02.01.2027).** Vollscan nicht belegt; LINK04 führte den exakten Snapshot-Abgleich über Hashmap aus, LINK_FINAL01 ist eingefroren. Nicht als neue Pipeline starten. Siehe [STATUS](../../docs/STATUS.md).

Auftrag: erster Schritt der Entitäten-Nachbearbeitung. Alle 76.153 Einträge
aus dem finalen FULL01-Archiv (1.898 Objekte; 46.811 accepted, 24.484
candidate, 4.858 ambiguous) verarbeiten, unabhängig von NER-Klasse und Status.
21.895 eindeutige normalisierte Oberflächen, aus tatsächlichem Input geprüft.
**Keine** GND-Validierung, keine Identitätswahl, keine Status-/Typänderung.

Offline-Wiederverwendung der vollständigen dünnen DICT02-Snapshots
`gnd_personen`, `gnd_orte`, `gnd_organisationen`, `gnd_sachbegriffe`.
Letztere separat berichtet; keine Änderung an den 13 NER-Klassen. Jeder
Index mit SHA256 und Dokumentzahl geprüft. Kein Berlin-Filter, kein
Stopwortfilter und keine neue OpenSearch-Abfrage. Aho-Corasick (2.3.1)
wie DICT02: je 50.000 Katalogdokumente eigener Automat, alle Namen/Aliasse
inkl. ausgewählter invertierter Personenvarianten. Normalisierung wie DICT02
(Unicode NFC/casefold, Whitespace, Strich/Apostrophvarianten). Jede
normalisierte NER-Oberfläche gegen alle Teilbäume. Volltreffer (gesamte
normalisierte Oberfläche) getrennt von wortgrenzengebundenen Teiltreffern,
keine Fuzzy-Suche. Alle passenden Katalogzeugen und Namensvarianten erhalten,
einschließlich Homonyme, ohne Kappung; fehlende IDs bleiben null.
Teiltreffer sind Diagnostik, keine IDs der gesamten Fundstelle.

## Ausführung

Daten verbleiben privat. DICT02-Snapshots befinden sich laut dokumentiertem
Hetzner-Lauf unter `/mnt/HC_Volume_106407061/ent_04a_dict02_01`, jeweils in
Unterordnern mit `catalog.jsonl.gz` und `snapshot.json`. Entweder auf Hetzner
ausführen (kein erneuter Export) oder dieselben vier unveränderten Snapshots
und FULL01 privat auf Netcup bereitstellen. Keine Annahme eines vorhandenen
Netcup-Mounts oder Serverzugangs.

```bash
# Erst tatsächliche Position des privaten Ergebnisarchivs bestimmen.
SOURCE=/pfad/zum/ENT_04A_FULL01_Ergebnisse.zip
VOLUME=/mnt/HC_Volume_106407061
bash run_post01.sh "$SOURCE" "$VOLUME/ent_04a_dict02_01" "$VOLUME/ent_04a_post01_01"
```

Der Runner benutzt standardmäßig den DICT02-Venv im Snapshot-Stammverzeichnis.
Bei anderer Umgebung `POST01_PYTHON=/pfad/zur/venv/bin/python` setzen (Python
3.11+ und pyahocorasick==2.3.1). Kein Installer, keine Netzwerkverbindung.
Ein Prozess, 6-GiB virtueller Speicher, 3-GiB MemAvailable-/2-GiB
Festplattengate, exklusiver Lock. Fortsetzung mit gleichen Eingaben,
Code- und Snapshot-Hashes sowie gleichem Ausgabeordner; abgeschlossene
Shards transaktional gespeichert. Für geänderten Code/Eingaben neuer Ordner.

## Ausgabe

- `entities_gnd_evidence.jsonl`: vollständige originale Objekt-/Entitätsstruktur
  plus `gnd_evidence` je Entität (normalisierter Schlüssel, Voll-/Teiltreffer-Indizes).
- `surface_matches.jsonl`: jeder normalisierte Schlüssel, alle vier Indizes,
  je Voll-/Teiltreffer die Katalogschlüssel (auch leere Trefferlisten).
- `witnesses.jsonl`: Join über `idx,key`, alle GND-ID-Kandidaten, Dokument-IDs,
  Rohname, Suchvariante und Regel. Keine Wiederholung großer Listen je Mention.
- `SUMMARY.json`: Trefferabdeckung je Index, ursprünglichem NER-Typ und
  Status; Mehrfachindex-Volltreffer, Teiltreffer, ohne Volltreffer,
  Zeugen- und ID-Zahl. Trefferquote ist keine fachliche Precision.
- `run.json`, `status.json`, `scan.sqlite` (Checkpoint),
  `ENT_04A_POST01_Ergebnisse.zip` (nur bei vollständiger Verarbeitung).

Lokal: 5 Tests mit nativer pyahocorasick 2.3.1 bestanden, inklusive
Homonyme, Indexkonflikt, Unicode, Teiltreffergrenzen, Shard-Union,
Quell-/Snapshot-Gates und vollständiger Erhalt der Eingabe. FULL01-Archiv
lokal SHA256-geprüft und tatsächliche 76.153 Fundstellen verifiziert.
Der vollständige Scan mit 8,68 Mio. GND-Dokumenten wurde noch nicht
ausgeführt; es liegen keine GND-Trefferzahlen vor.
