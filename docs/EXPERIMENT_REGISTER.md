# Experiment- und Artefaktregister

Stand 02.01.2027, historischer Bericht und private Wiederherstellbarkeit
getrennt. Vollständiges Detailregister der letzten 18 Ergebnisartefakte mit
Hashes: [ENT_PILOT_AGGREGATES](ENT_PILOT_AGGREGATES_2027-01-02.json).
Zusätzliche historische Dateinamen und Hashes in den jeweiligen Befunden.
Nicht alle historischen Runs sind öffentlich replizierbar.

## Private Sicherung

Artefaktname `AI_Museum_Pipeline_Experimentarchiv_20270102.zip`, SHA-256
`8e15f68212f488e8fd6ede8d8550452e4fe47208f57cdf30cdbfafcee2a7cc22`.
Gesichert in der privaten Projekt-Dateiablage, Zugriff über den Betreiber.
277 belegte Dateien: 27 ursprüngliche Paket-ZIPs, 250 Code-/Prompt-/Test-
und Dokumentationsdateien aus 41 Quellordnern. Internes MANIFEST.json enthält
Member-SHAs und 47 im Arbeitsbereich gefundene Ergebnis-/Input-Dateireferenzen
mit SHA; **diese 47 Dateien sind nicht im Archiv eingebettet**. ZIP und
Memberhashes lokal geprüft. Originalpakete können private Daten enthalten;
nicht veröffentlichen. Code aus Arbeitsordnern ist nicht automatisch
identisch mit repariertem Hostcode. Aus Original-ZIP und Hostmanifest
rekonstruieren, niemals nur Dateinamen vergleichen. Keine vollständige
Host-/Restoreprüfung behauptet.

| Gruppe | Befund | Wiederherstellung / Status |
|---|---|---|
| ENT_00–03 | [ENT_PILOT](ENT_PILOT_2026-12-27.md) | Originalexport/IDs fehlen; Originalarchive privat, kein neuer Lauf |
| GL01–03/HT01 | Roadmap und einzelne Befunde | öffentliche experiment-Skripte, private Inputs |
| GL04/05, BERT01, DICT01/02 | datierte GL/BERT/DICT-Befunde | private Quellsnapshots, AIOs; SBB-Hostpatch separat noch zu sichern |
| GL06, TIME01, DICT03, COMP01/FUSE01 | [Befund](ENT_04A_GL06_TIME01_COMP01_FUSE01_BEFUND_2026-12-30.md) | Hetzner/Netcup-NEXT-Pakete und Quellsnapshots |
| LLM01, NuExtract R2, CASC01 | LLM-/CASC-Befunde | private Pakete/Repair-Code, Hoständerungen ggf. nicht enthalten |
| GOLD01–04, SILVER100 | [Status 01.01.](ENT_STATUS_2027-01-01.md) | Originalpakete und Robust-/Parallel-Varianten; KI-silver, kein BENCH100 |
| FULL01, ENT04B R1/R2/Qwen | [Final](ENT_STATUS_2027-01-02_FINAL.md) | Quellsnapshots und Qwen-Paket; FULL01 Hostpatch nachreichen |
| LINK01–09, STATUS01, B-LINK01, FINAL01 | Final und Aggregate-JSON | private Quellsnapshots/Pakete, mehrere Ergebnisarchive in privater Ablage; kein neuer Lauf |
| POST01 | [Delivery](../delivery/ENT_04A_POST01/README.md) | öffentlich; nur lokaler Test, kein Vollscan |
| OBJ_KI_AUDIT01/QA01 | [Audit](ENT_04B_QUELLEN_AUDIT_2027-01-01.md) | private Quellsnapshots; keine Nacharbeit ausgeführt |
| QA02–10 | [Status 02.01.](ENT_STATUS_2027-01-02.md) | private Quellsnapshots/Pakete und Archive |
| QA11–16 | [Methodenvertrag](OBJ_QA11_16_METHOD_2027-01-02.md) | Original-AIO exakt gesichert; aktueller Hostabschluss fehlt |
| SAM3/Hybrid01/Pilot09, HOI, SGG, VFM01–03 | [SAM3-Bericht](SAM3_PILOT_2026-12-21.md) | Code/Archive in dieser Sitzung nicht wiedergefunden; Hostinventur und Betreiberarchiv klären |
| POSE01/02 | Roadmap Rang 1, RTMW-M Arbeitswahl | eigener Befund und Läufe fehlen in dieser Sitzung; keine Zahlen erfinden |
| Rang 3–7/10–13 | Roadmap | Konzept, kein neuer Laufauftrag |

## Registerverfahren

Jede Lauf-ID speichert Quelle/Parent-SHA, Paket und Code-SHA, Modellrevision /
GGUF-Hash, Runtime-ID, Parameter, Hostrolle, Lock-/Checkpointvertrag, Zeitpunkt,
Soll/Ist, Ausschlüsse, Ergebnis-SHA und private Ablagekennung. Quellsnapshot,
Originalpaket, Hostpatch und Ergebnis getrennt. Betreiber aktualisiert private
Ablage und Zuständigkeit; öffentliche Register nur bereinigte Angaben.
Bei fehlender Quelle oder Hostpatch explizit "unbekannt", nicht neu erzeugen.

Die beiden lesenden Hostinventuren sollen die noch fehlenden Modellmanifeste,
tatsächlich ausgeführten Codeversionen, Archivorte und Strukturverträge
identifizieren; danach gezielt sichern. Kein erneuter Vollauf.

## Nachtrag Betreiberinventuren 02.01., 18:23/18:29 MEZ

[Visuelles Artefaktregister](VISUAL_ARTIFACT_REGISTER_2027-01-02.json): zahlreiche zuvor fehlende Pakete und Ergebnisarchive auf Netcup lokalisiert, noch nicht in privates Sicherungsarchiv zurückgesichert. [Hostbefund](HOST_INVENTORY_2027-01-02.md) mit Grenzen und Modellmanifest. Keine neue Inferenz; POSE-Befund erst aus vorhandenen Ergebnisarchiven ableiten.


## Nachtrag: gesicherte visuelle Experimente, 02.01.2027

`VISUAL_EXPERIMENTARCHIV_01.zip` privat erhalten und geprüft: 29 enthaltene ZIPs, alle CRC-Tests bestanden; 27 Größen und 22 vorher bekannte SHA-256 stimmen. Zwei VFM03-ZIPs (vor Resume und final) neu lokalisiert. [Archivregister](VISUAL_ARCHIVE_VERIFIED_2027-01-02.json), [POSE01/02-Befund](POSE_01_02_BEFUND_2027-01-02.md). POSE01 12 Arme auf 40 Bildern, POSE02 fünf auf 300 Bildern, keine Modellfehler; RTMW-M wirtschaftliche Arbeitswahl, keine unabhängige Keypoint-Qualitätsmessung. VFM03 7 Einzelarme + 4 Fusionen; Giant TIME_BUDGET, kein Qualitätsurteil. Keine erneute Inferenz. Die ursprünglichen SAM3-Vollauf-Pakete und exakte Host-Restoreprüfung sind damit nicht automatisch gesichert.
