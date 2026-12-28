# ENT_04A_GL02 – Methodenkritik und Modellauswahl (28.12.2026)

GL01 ist ein technischer Entwicklungsversuch, kein abschließender Modellvergleich. Tatsächlicher [Runner](../experiments/ent_04a_gl01.py): 13 kurze deutsche Labels ohne Typbeschreibungen, ein gemeinsames Schema, Schwelle 0,3, Fenster 128 Wörter mit 32 Überlappung. Das Modell `fastino/gliner2-multi-v1` ist der mehrsprachige Span-Checkpoint (mDeBERTa-v3-base), keine Small-Variante. Seine veröffentlichte Konfiguration setzt max_width=8. Die Parameterangabe im generischen Modellkartentext (205M) weicht von der gerundeten Tensoranzeige (0,3B) ab; die exakte Anzahl nicht daraus ableiten. Die Kontextmethode war fensterbasiert und daher kein ungeteilter Vollkontext. Die ungeprüfte Vorannotation enthält verschachtelte und mehrdeutige Einträge, daher F1 nur als Übereinstimmung mit ihr. Keine Qualitätsfreigabe. Die aus GL01 beobachteten Fehler (Berufsrollen, allgemeine Sachbegriffe, bestehende Ereignistypen) legen engere Typbeschreibungen nahe.

## Modellkandidaten

- [GLiNER2 Multi](https://huggingface.co/fastino/gliner2-multi-v1): bereits lokal vorhanden und feste Revision. [Typbeschreibungen](https://github.com/fastino-ai/GLiNER2/blob/main/tutorial/2-ner.md) werden unterstützt; ob die Genauigkeit auf den Museumsdaten steigt, ist zu messen.
- [GLiNER2.5 Multi](https://huggingface.co/fastino/gliner2.5-multi-v1): 287M laut Modellkarte, Boundary-Decoder ohne feste Spanbreite, weiter begrenzt durch Kontextfenster. Safetensors ca. 1,15 GB; optionaler separater Test, auch relevant für spätere Relationsextraktion.
- [SauerkrautLM-LFM2.5-GLiNER](https://huggingface.co/VAGOsolutions/SauerkrautLM-LFM2.5-GLiNER): LFM2.5-350M-Backbone, explizit deutsch mehrsprachig, ca. 1,64 GB Gewichte. Herstellervergleich auf deutschem CrossNER: F1 69,0 gegenüber älterem GLiNER Multi v2.1 46,8; nicht gegen GLiNER2.5 und nicht auf Museumsdaten. Alternative ältere [SauerkrautLM-GLiNER](https://huggingface.co/VAGOsolutions/SauerkrautLM-GLiNER) mit mmBERT, 68,7 im selben Herstellervergleich.
- [Knowledgator GLiNER-X-large](https://huggingface.co/knowledgator/gliner-x-large): ca. 0,9B Parameter, Deutsch explizit, ca. 3,46 GB FP32-Checkpoint. Größere Alternative, aus Platzgründen gestaffelt evaluieren. Anbieterwerte (de_pud) nicht unmittelbar mit Museumsdaten vergleichbar.
- [SBB/sbb_ner](https://huggingface.co/SBB/sbb_ner): historisches und zeitgenössisches Deutsch, PER/LOC/ORG; Spezialvergleich, keine Abdeckung aller 13 Klassen. [HIPE](https://hipe-eval.github.io/HIPE-2022/about) liefert fachlich einschlägige historische Benchmarks.
- HeidelTime und Python separat für Datierungen; LLM-basierte Explizitextraktion als späterer Vergleich, keine externe Übermittlung von Rohdaten und keine Freigabe weiterer Hardware.

## Retest

[GL02 Runner](../experiments/ent_04a_gl02.py), same revision und zehn unveränderte Objekte. A/B Eingaben unverändert, Schwelle 0,3, überlappende Spans; drei über dieselben Typ-IDs vergleichbare Schemata: kurze deutsche Labels plus deutsche Beschreibungen, kurze englische Labels, englische Labels plus englische Beschreibungen. Gegen GL01 kurze deutsche Labels vergleichen. Optional englische Beschreibungen mit kleinerem Kontextfenster, getrennt ausweisen. Keine objektspezifischen Beispiele in den Typdefinitionen. Danach optional v2.5 unter identischem Schema. Nur ein CPU-Thread, bereits vorhandene virtuelle Umgebung und Cache für v2. Verfügbare Festplatte für zusätzliche v2.5-Gewichte vor Download prüfen. Weitere Modelle erst nach GL02-Analyse und Speicherprüfung.

Vor Modellentscheidung menschlich geprüfte Referenz auf unabhängiger Stichprobe; gemeinsamer Span-/Typ-Vergleich, zusätzlich korrekte neue Entitäten gegenüber vorhandenen strukturierten Angaben, Fehler nach Typ, Laufzeit und Kosten pro Objekt. GL02 ist implementiert und Mapping synthetisch und am eingefrorenen Eingabeformat getestet, tatsächliche Inferenz ausstehend.


## Entscheidung vom 28.12.2026 – weitere GLiNER-Kandidaten nach GL02

Sebastian begrenzt den nächsten Modellvergleich auf **höchstens zwei zusätzliche Modelle der GLiNER-Familie**, möglichst derselben Technologiegeneration (2026) wie die bereits geprüften Modelle. Die Klassen müssen zur Inferenzzeit frei vorgebbar sein. Andere Zero-Shot-Architekturen sind nicht Teil dieses Vergleichs.

**Ausgewählt, noch nicht auf den Museumsdaten geprüft:**

1. [VAGOsolutions/SauerkrautLM-GLiNEREL-314m](https://huggingface.co/VAGOsolutions/SauerkrautLM-GLiNEREL-314m) – mehrsprachiges GLiNER-basiertes Modell (314M), unterstützt Deutsch und frei definierbare Entitätsklassen. Die Modellkarte dokumentiert deutsche NER-Benchmarks (RED^FM, MobIE) und Vergleiche mit GLiNER2.5. Anbieterbefunde sind keine unabhängige Bestätigung für die Museumsdaten. Die zusätzliche Relationsextraktion ist für einen späteren Arbeitsschritt interessant, aber nicht Gegenstand der nächsten NER-Prüfung.
2. [knowledgator/gliner-relex-multi-v1.0](https://huggingface.co/knowledgator/gliner-relex-multi-v1.0) – mehrsprachige GLiNER-Relex-Variante (ca. 0,3B), frei vorgebbare Entitätstypen, optionale Typbeschreibungen und reiner NER-Modus ohne Relationsextraktion. Die [GLiNER-Relex-Arbeit](https://arxiv.org/abs/2605.10108) stammt aus Mai 2026 und belegt die Architektur; ein Qualitätsvorteil speziell bei deutscher NER oder auf den Museumsdaten ist nicht nachgewiesen.

**Abgrenzung:** Die oben aufgeführten SauerkrautLM-LFM2.5-GLiNER-, älteren SauerkrautLM-GLiNER- und GLiNER-X-large-Kandidaten bleiben als historische Vorauswahl dokumentiert, sind aber für diesen nächsten Vergleich zurückgestellt. Otter wird nicht in den GLiNER-Familienvergleich aufgenommen. SBB/sbb_ner gehört als klassisch feintrainierter BERT-NER-Encoder mit festen Klassen (PER/LOC/ORG) in einen gesonderten BERT/RoBERTa-Modellvergleich.

**Fragestellung:** GLiNER2 bleibt die vorläufige Referenz aus GL02; GLiNER2.5 ist bereits als Vergleich vorhanden. Können die beiden neuen Kandidaten die NER-Kernklassen besser erkennen, und wie lassen sich die schwierigeren Klassen abdecken? Ein späterer Test soll auf denselben eingefrorenen Eingaben und vergleichbaren Typ-IDs/Spans aufsetzen. Die bisher beste Konfiguration (kurze englische Labels auf deutschsprachigem, zusammengeführtem und fensterbasiert verarbeitetem Text) dient als Ausgangspunkt; modellspezifische Schwellen transparent festhalten. Die ungeprüfte Vorannotation bleibt ein Vergleichsmaßstab, kein Goldstandard.

Dies ist ausschließlich eine **Auswahl- und Dokumentationsentscheidung**. Keine Modellinstallation, kein Download, keine Inferenz und keine Freigabe weiterer Rechenressourcen.


## Entscheidung vom 28.12.2026 – BERT/RoBERTa-Weg (klassisch trainierte NER-Modelle)

Sebastian begrenzt diesen **separaten** Modellvergleich auf genau drei bereits auf feste NER-Klassen feintrainierte BERT/RoBERTa-Encoder. Keine GLiNER- oder sonstigen Open-Type-/Zero-Shot-Modelle, keine untrainierten Basis-Encoder.

| Ausgewählter Checkpoint | Architektur und feste Klassen | Begründung und Evidenz |
| --- | --- | --- |
| [SBB/sbb_ner](https://huggingface.co/SBB/sbb_ner) | Multilinguales BERT-Base; PER, LOC, ORG | Fachlich naheliegende Referenz der Staatsbibliothek zu Berlin (QURATOR, [KONVENS 2019](https://konvens.org/proceedings/2019/papers/KONVENS2019_paper_4.pdf)); Anpassung an historische deutschsprachige OCR-Texte und Training mit historischen und gegenwärtigen deutschen NER-Daten. Apache-2.0. |
| [13fragments/ner-german-historic-large](https://huggingface.co/13fragments/ner-german-historic-large) | XLM-RoBERTa-Large (ca. 560M); PER, LOC, ORG, MISC | Bevorzugter Kandidat für historische Texte. Laut Anbieter auf denselben historischen Testdaten (SoNAR, HisGermaNER, Europeana) Entity-F1 78,6 % gegenüber 68,0 % bei Flair; auf GermEval 2014 90,7 % gegenüber 88,2 %. Jeweils gemeinsames PER/LOC/ORG-Schema, Anbieterbefunde; historische Tests beschränken sich auf Zeitungen. CC BY-SA 4.0, lokale ONNX-CPU-Inferenz möglich. [Evaluationsdetails](https://huggingface.co/13fragments/ner-german-historic-large/blob/main/eval/RESULTS.md). |
| [flair/ner-german-large](https://huggingface.co/flair/ner-german-large) | XLM-RoBERTa-Large, dokumentweiter FLERT-Kontext; PER, LOC, ORG, MISC | Etablierte Referenz für gegenwärtiges Deutsch, [FLERT (2020)](https://arxiv.org/abs/2011.06993). Modellkarte berichtet 92,31 % F1 auf dem revidierten deutschen CoNLL-03-Benchmark; nicht direkt mit den anderen Benchmarkwerten vergleichbar. |

**Vergleichsgegenstand:** Personen (PER), Orte (LOC) und Organisationen (ORG) sind die gemeinsame Schnittmenge der drei Modelle. MISC bei den beiden XLM-R-Modellen separat protokollieren, nicht pauschal auf beliebige museumsbezogene Klassen abbilden. Keines der drei besitzt eine eigene Zeitklasse; HeidelTime/Python für Zeitangaben bleiben ein separater Pfad. Spätere Auswertung auf identischen Eingaben und gemeinsamen Zeichenpositionen/Typen; auch Vergleich mit der vorläufigen GLiNER2-Referenz auf der gemeinsamen Klassenschnittmenge möglich. Anbieterwerte sind keine nachgewiesene Qualität auf den Museumsdaten.

**Status:** Kandidatenauswahl dokumentiert; kein Download, keine Modellinstallation, kein Training, keine Inferenz und keine Lauf-Freigabe. Die beiden ausgewählten GLiNER-Kandidaten im vorangehenden Abschnitt bleiben davon unverändert.

## ENT_04A_GL03 – Umsetzung des nächsten GLiNER-Vergleichs

[All-in-one-Runner und recherchierte Modellhinweise](../experiments/ent_04a_gl03/README.md): zwei fest gepinnte Checkpoints, identische private TOP10-Quelle (SHA256-Gate), 13 kanonische Klassen, lokaler CPU-Venv, gemeinsame Vergleichsvarianten und modellbezogene Varianten; NER-only. Synthetische Tests 10/10 und Python-/Shell-Syntax geprüft. Noch keine Modellausführung auf Hetzner, keine Produktionsfreigabe. Die BERT/RoBERTa-Kandidaten werden in diesem Lauf nicht ausgeführt.
