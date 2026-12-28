# ENT_04A_GL03 — All-in-one-Paket für Hetzner, 28.12.2026

Roadmap 2.4a, GLiNER-Weg. Zwei beschlossene zusätzliche Checkpoints, identische zehn Entwicklungsobjekte und 19 Original-Museumsfelder aus GL02. Keine Datenbank, keine KI-Felder, keine Relationsextraktion, keine API-Inferenz, kein Training. **Keine Produktionsfreigabe.**

## Start auf dem gewöhnlichen Hetzner-CPU-Server

ZIP in einen privaten Arbeitsordner kopieren und entpacken. Python 3.10–3.12 mit `venv`, Bash, GNU `timeout`, `flock`, Netzwerkzugang zu PyPI, PyTorch-CPU-Index und Hugging Face erforderlich. Mindestens 6 GiB freier Platz für Einrichtung und Modelle. Der Runner benutzt die private Original-JSON, die bereits GL02 verwendet hat; sie ist bewusst nicht enthalten. Genau die Datei verwenden, deren SHA-256 `9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add` ist. Kein Ersatzkorpus. Test vor Installation.

```bash
unzip ENT_04A_GL03_AIO.zip
cd ENT_04A_GL03_AIO
# Den echten Pfad aus dem GL02-Lauf verwenden (kein Platzhalter-Dateiname aus diesem Paket).
bash run_gl03.sh /PFAD/ZUR_BISHERIGEN_TOP10.json "$HOME/ent_04a_gl03_01"
```

Für einen Hintergrundlauf (`nohup`) denselben Befehl ausführen, Log in einem privaten Ordner speichern. Abgebrochene Läufe mit exakt demselben Quellpfad und Run-Verzeichnis wieder starten. Vollständige je-Objekt/Variante/Arm-Checkpoints bleiben erhalten; Änderungen von Code, Schema, Modellrevision und Paketversionen blockieren Wiederaufnahme. Beide Modelle laufen nacheinander, auch wenn eines ausfällt. Standardzeitlimit je Modellprozess (inkl. Download): 120 min; `GL03_TIMEOUT=180m` o. ä. optional. Ein Compute-Thread, FP32 CPU, separater Venv; kein Zugriff auf den produktiven Venv. Bei Installationsfehler nicht manuell auf unkalkulierte Modellversionen wechseln.

**Rückgabe:** `~/ent_04a_gl03_01/ENT_04A_GL03_Ergebnisse.zip` – nur privat weitergeben, da Vorhersagen Objekt-IDs und Quelltext-Spans enthalten. Status `COMPLETE` nur wenn beide Modellprozesse und Vergleich erfolgreich liefen. Bei Teilfehler ZIP dennoch vorhanden, sofern Setup erfolgreich war. Kein Originalkorpus, keine Modellgewichte und kein Venv im ZIP. Laufzeiten sind ohne Modellladen und Smoke-Tests; Modellstart/Download gehen aus Logs hervor.

## Modellspezifische Best Practices und Gründe

### SauerkrautLM-GLiNEREL-314m (VAGO)

- Checkpoint [9424e1eb432625b356ec73ea701c5d2b31cbc162](https://huggingface.co/VAGOsolutions/SauerkrautLM-GLiNEREL-314m/commit/9424e1eb432625b356ec73ea701c5d2b31cbc162), 314,2M; ca. 633 MB Gewichte; LFM Open License v1.0. Lizenz vor produktiver Nutzung gesondert bewerten.
- Offizielle [Modellkarte](https://huggingface.co/VAGOsolutions/SauerkrautLM-GLiNEREL-314m) und [glinerel-fast 0.1.1](https://pypi.org/project/glinerel-fast/0.1.1/): dokumentierte CPU-API, lokale Pfade, FP32, frei wählbare Labeltexte und Per-Label-Schwellen. Anbieter berichtet FP32-Ausgabeübereinstimmung mit Referenz in seinen Tests, keine unabhängige Museumsvalidierung. Auf Linux laut Anbieter nicht dieselben Beschleunigungen wie auf Apple-CPU voraussetzen.
- NER-only: `extract(..., entities=labels, relations=[], entity_threshold=.3, batch_size=1, trim_punctuation=True, merge_mentions=False)`. Die Bibliothek führt native Spanauswahl durch; keine dokumentierte Alternative zur erzwungenen Überlappungs-/Mehrfachlabelsteuerung. Nicht mit Relex-Decoder gleichsetzen. Keine vermeintliche Beschreibungs-Unterstützung: `entities` als Dictionary bedeutet Label→Schwelle, nicht Label→Beschreibung.
- Lange Texte nicht still kürzen; Anbieter empfiehlt bei langen Dokumenten Segmentierung. 128/32 als Vergleichsarm, 64/16 und zusätzlich 256/64 als explorative Kontextvarianten. Letztere nur für Sauerkraut, kein direkter GL02-Arm. Die Modellkarte zeigt deutsche Entity-Benchmarks RED^FM und MobIE, Schwellen sind benchmarkabhängig. Grafiken wurden nicht numerisch ausgewertet; kein behaupteter F1-Vorsprung auf Museumsdaten.

### GLiNER-Relex-Multi-v1.0 (Knowledgator)

- Checkpoint [e990d9ba6f471b846f7d78bf7e4b4dab11761ada](https://huggingface.co/knowledgator/gliner-relex-multi-v1.0/commit/e990d9ba6f471b846f7d78bf7e4b4dab11761ada), ca. 0,3B; ca. 1,28 GB Gewichte, Apache-2.0. [Modellkarte](https://huggingface.co/knowledgator/gliner-relex-multi-v1.0), [Konfiguration](https://huggingface.co/knowledgator/gliner-relex-multi-v1.0/blob/main/gliner_config.json), [Paper (Mai 2026)](https://arxiv.org/abs/2605.10108), [offizielle GLiNER-Dokumentation](https://github.com/urchade/gliner/blob/main/docs/usage.md), [GLiNER 0.2.31](https://pypi.org/project/gliner/0.2.31/).
- API `inference(texts=[...], labels=..., relations=[], return_relations=False, flat_ner=False, multi_label=True, threshold=.3, batch_size=1)`. Anbieter empfiehlt Entitätsschwellen 0.3–0.5. Verschachtelte Fundstellen/Mehrfachlabels bleiben möglich. Punktgenaue Originaloffsets prüfen; Warnungen über Kürzung blockieren die Variante. `max_len=2048` und Backbone `max_position_embeddings=512` sind nicht als garantierte Kontextqualität zu interpretieren; Labelprompt und Subwörter erhöhen Eingabelänge. Deshalb 128/32 und 64/16 Wörter statt pauschal langer Dokumente. Die native Beschreibungsschnittstelle wird separat mit den GL02-Englischdefinitionen und 64/16 getestet. Das Paper evaluiert vor allem Relationen; NER-Vorsprung auf deutschem Museumstext bleibt offen.

## Versuchsplan

| Variante | Modelle | Eingabe |
|---|---|---|
| `en_labels` | beide | GL02-englische Labels, Einzel- und Kontextfelder, 128/32 |
| `de_labels` | beide | die 13 deutschen kurzen Originalklassen, Kontext, 128/32 |
| `en_specific` | beide | präzisere kurze englische Namen für dieselben 13 Typen, Kontext, 128/32 |
| `en_labels_short` | beide | englische GL02-Labels, Kontext, 64/16 |
| `en_labels_long` | nur Sauerkraut | englische GL02-Labels, Kontext, 256/64 |
| `en_desc_short` | nur Relex | englische GL02-Labeldefinitionen, Kontext, 64/16 |

Die 13 kanonischen Typ-IDs sowie Feldreihenfolge und zusammengesetzter Text entsprechen GL02. Fenster sind explizite Whitespace-Char-Spans; trotz gleicher nomineller Fensterlängen können die native Tokenisierung, Randbehandlung, Interpunktion und Decoder von GL02 und zwischen den Modellen abweichen. Nicht behaupten, die neuronalen Eingaben seien byteidentisch. Alle überlappenden Fenster werden über Objekt, Feld, Typ und exakte Zeichenposition dedupliziert; der höchste native Score bleibt erhalten. Treffer außerhalb von Originalfeldern werden gesondert protokolliert.

Native Inferenz einmal bei Schwelle 0,3, anschließend exakte Nachfilterung 0,3–0,9 pro Typ. Das ist eine Auswertung der gelieferten Kandidaten, keine Garantie der Gleichheit mit separater nativer Dekodierung bei jeder Schwelle. Konfidenzen verschiedener Modelle nicht als kalibrierte Wahrscheinlichkeiten vergleichen. Schwierige Klassen gezielt über die Alternativlabels testen, keine angepassten Beispiele aus den zehn Objekten. Der spätere unabhängige Test entscheidet, nicht die Auswahl auf der Entwicklungsstichprobe.

## Auswertung und Dateien

Je Modell `run.json`, `predictions.jsonl`, `discarded.jsonl`, `summary.json`, `threshold_sweep.csv`, `COMPLETE.json`; gemeinsame `comparison.json` (exakter Modell-zu-Modell-Abgleich, keine Qualitätsaussage), `status.json`, Logs und Paketversionen. Checkpoints pro Objekt und Arm für Wiederaufnahme. Bei Teilfehler keine Modellrangliste.

Optional dritter Shell-Parameter: private Referenz-JSONL mit einem Datensatz je Gold-/Vorannotierungsfundstelle, Felder `obj`, `field`, `type`, `start`, `end` (optional `text`); Zeichenoffsets relativ zum Originalfeld, Typen gemäß schema.py. Doppelte Schlüssel werden abgelehnt. Die Referenz wird an der eingefrorenen Quelle geprüft. Die Ausgabe enthält pro Arm/Variante/Typ/Schwelle exakte Übereinstimmung, Präzision, Recall und F1; eine ungeprüfte LLM-Vorannotation ist **kein Goldstandard**. Keine automatische Schwellenentscheidung auf TOP10. Kein Referenzfile im Ergebnis-ZIP.

## Autorenprüfung / bekannte Restgrenzen

Python-Syntax, Shell-Syntax, ZIP-Integrität und synthetische Unit-Tests (Offsets, Abdeckung, Deduplizierung, Eingabe-Hash, Fehlerfälle, Vergleich) geprüft. **Keine echte Modellinferenz und kein Paketinstallations-/CUDA-Test im Autorenworkspace**; tatsächliche APIs und Abhängigkeiten werden im Hetzner-Venv erstmals gemeinsam ausgeführt. Die Modellgewichte sind nicht enthalten. Sollte eine API/Installation/Decoderwarnung scheitern, Status und Log zurückgeben; kein automatischer Austausch der Checkpoints. Kein Zugriff auf produktive Datenbank. Die Quellenverifikation auf dem Server ist vor jedem Lauf zwingend.
