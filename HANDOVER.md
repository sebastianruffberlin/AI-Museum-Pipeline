# Projektübergabe – AI Museum Pipeline

Stand: 02.01.2027, Übergabereview auf Basis des Commits
`845e51929cfe6274163c08541bf15f300cbdd78b`. Kein Live-Serverzugriff dieser Sitzung.

**Arbeitsbranch:** `delivery/ent-04a-post01-20270101`. main nicht ändern,
nicht mergen und keinen Release auslösen ohne ausdrücklichen Auftrag.

Für jeden neuen Chat zuerst lesen:
1. [Aktueller Arbeitsstand](docs/STATUS.md) und [Laufregister](docs/RUN_REGISTER.json).
2. [Betrieb und Transfer](docs/OPERATIONS.md), [Entscheidungsregister](docs/DECISIONS.md).
3. [Roadmap](docs/ROADMAP.md), [Pilotabschluss](docs/ENT_STATUS_2027-01-02_FINAL.md).
4. Für den unmittelbar nächsten Auftrag [QA11–16](docs/OBJ_QA11_16_METHOD_2027-01-02.md).
5. [Experimentregister](docs/EXPERIMENT_REGISTER.md), [Datenvertrag](docs/DATA_MODEL.md),
   [Glossar](docs/GLOSSARY.md) und [Review-Folgearbeiten](docs/HANDOVER_REVIEW_2027-01-02.md).

## Sofortiger Anschluss

- Betreiber nach dem **bestehenden** Netcup-Lauf QA11–16 fragen. Run
  `obj_qa11_16_01`, zuletzt als gestartet gemeldet; aktueller Zustand unbekannt.
  Keine doppelte Inferenz. Abschlussarchiv und SHA, Log-Ende, 140 Sollaufträge,
  technische Ausschlüsse und die getrennten Schema-Smokes bilanzieren.
- Die sechs Blinddateien existierten als erzeugte private Artefakte. Es ist nicht
  nachgewiesen, dass alle 18 Antworten vorliegen. Vor externer Übermittlung
  bestehende Freigabe und Datenklasse prüfen. Keine Vorbefunde im Blindprompt.
- Parallel nur lesende Host-Inventur (siehe OPERATIONS). Keine Modelle laden,
  keinen DB-Schreibzugriff, kein Neustart oder Cleanup.
- Rang 2.4a/b und Linking abgeschlossen als Pilot, nicht fachlich verifiziert.
  2.4c pausiert; keine LINK10+-Läufe oder neue NER-Runde. SAM/VFM nicht neu
  starten; 2.1/2.3 warten auf besseren Originalexport.
- Nach QA-Auswertung nächste Priorität gemeinsam entscheiden. Kein selbständiger
  Übergang zu B/C, Vollbestand, Release oder Produktion.

Die Repository-Dokumentation enthält bewusst keine privaten Rohdaten oder
vollständigen Betreiberpfade. Die private Ablage wird durch den Betreiber
übergeben; ein Chat ohne diese Artefakte kann planen, aber nicht eigenständig
Live-Betrieb übernehmen. Die dokumentierte Inferenzqualität ist explorativ,
nicht menschlich validiert. Ein vollständiger fachlicher und operativer Status
sind getrennte Aussagen.
