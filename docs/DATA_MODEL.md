# Datenlandkarte und Statusgrenzen

Stand 02.01.2027, aus versioniertem Profil, SQL und Pilotbefunden. Kein
Live-DDL-Dump; fehlende Tabellen/Spalten sind als offene Strukturfrage zu
behandeln. [Bestandsaudit](ENT_04B_QUELLEN_AUDIT_2027-01-01.md) ist die
maßgebliche detaillierte Feldübersicht der 14 Relationen/192 Positionen.

| Ebene | Belegte Inhalte | Vertrag |
|---|---|---|
| Original | Inventarnummer, Sammlung, Bereich, Objektart, Titel, Ort, Maße, Material/Technik, Personen/Funktionen/Ereignisse, Datierung und von/bis, Orts-/Zeitbemerkung, Altschlagworte, Beschreibung, Kontext, Digitalisatbezug | museum.raw_objects (nur lesend), profiles/stadtmuseum-berlin/metadata.yaml; 22 Profilfelder, 19 FULL01-Felder ohne erste drei; IDs/Rollen/Leerpositionen im Originalexport noch offen |
| Bildmerkmale | Format, LAB, Palette, Chroma, Hue, Helligkeit, benannte Farben | database/core.sql, services/farbnamen; keine Interpretation aus Pixelwert allein |
| Caption | master_caption, res_qwen, res_gemma, text_visuell, text_kontext, Transkriptionsflag/Text | Core-Schema; Rohcaption, Master und Projektionen getrennt |
| Keywords | elf Cluster, Auditstatus, GND-Vorschlag/IDs, Modellherkunft | museum.enrichment_keywords; 40.864 vorhandene GND-Zeilen im Pilot, nicht unabhängige Wahrheit |
| Institutionelle Themen | Lauf, Synthese, Haupt-/Detailbegründung, Urteil und Status | private Wissensbasis, öffentliches Modul-Schema; Gründe nicht als neue historische Behauptung |
| Machine Heart | Lauf, Lesart, Belege, Nichtlesart, Judge, PAD | museum.emotion, museum.emotion_lauf, database/modules/emotion.sql; keine tatsächlichen Emotionen behaupten |
| Embeddings | DINOv3-L 1024, SigLIP2 1536, BGE-M3 1024 dense/sparse Textkanäle | Core-Schema und WORKFLOW; Qdrant-Collections museum und gnd_sachbegriffe am 02.01. beobachtet |
| SAM/VFM | Digitalisat, Motiv, Maske, Box, Score, Crop, Bildpaar; Pose/HOI/SGG | eigener Pilotbestand; stabiler Digitalisat-/Versions-/Crop-Schlüssel noch als Vertrag offen |
| ENT 2.4a/b | Spans mit Quelle/Feld, 13 Typen, Offset und Status | Textspan ist nicht Identität; 2.4b Rohcaptions/Transkription und Themenkontext separat |
| Linking | Objekt/Typ/NFC+casefold+Whitespace-Oberflächengruppe; Kandidatenpool, Suchumfang, Kontext, Konflikt, Kanäle | entities/groups JSONL privat, FINAL01 keine produktive Tabelle. ID-Paarzählung dedupliziert Objekt/Namespace/ID, nicht Span |
| QA | Feld, wörtlicher Beleg, Befund, Begründung und Status | Vorschlag, keine automatische Korrektur; A/B/C strikt getrennt |
| Zukunft | Dokumentpassagen, Ereignisrollen, Provenienzstationen, Graphkanten | explizite Quellen/Versionen/Unsicherheit, noch keine Freigabe |

## Schnittstelle und offene Punkte

Pipeline erzeugt Befunde; Sammlung Online KI entscheidet Projektion und
Nutzeroberfläche. Keine verifizierte Schnittstellenmatrix aus bloßen
Datenbankspalten ableiten. Vor späterer Integration Quelle, Status,
Evidence-Ref, Version, Widerruf, Rolle und Freigabe je Feld spezifizieren.
Für Identifikatoren Objekt-ID statt Oberflächenname; historische Rolle und
Zeitintervall separat. Kein automatischer Graphimport. Dokumentreferenz
erfordert konkrete Passage, nicht nur Ähnlichkeit.

[Betreiberinventur 02.01.](HOST_INVENTORY_2027-01-02.md): sechs OpenSearch-Mappings und Qdrant-Collections erfolgreich abgefragt; PG-Spaltenabfrage fehlgeschlagen.
Strukturinventur `tools/handover_inventory.py`: PG-Relationen/Spalten, lokale
OpenSearch-Mappings, Qdrant-Liste. Neo4j-Topologie und visuelle Tabellen/Views
aus Betreiberunterlagen ergänzen; keine erfundene DDL. Zurückgabe privat,
öffentliche Strukturliste erst nach Bereinigung. Original-IDs, Ursachen der
166 Kürzungen, R2-GL2-Ausschlussledger, stabiles Bild-ID-Schema,
projektionstaugliches Statusmodell bleiben gezielte Folgefragen.
