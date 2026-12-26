# Roadmap

## Erledigt

- modulare Python-Pipeline und Profil-Architektur;
- CPU/GPU-Referenzdeployment;
- manueller Clean-Room-Reproduzierbarkeitsnachweis;
- unbeaufsichtigtes Installer-MVP;
- Public-Release-Bereinigung des Referenzprofils;
- SSRF-Härtung des Embedding-Service, Docker-Build-Context-Absicherung,
  Entkopplung institutionsspezifischer Installer-Defaults.

## Als Nächstes

- finales Security- und Dependency-Audit der öffentlichen Historie;
- erstes öffentliches `v1.0.0`-Release;
- weitere Hardware-Profile;
- optionale öffentliche API-/Frontend-Schicht;
- breitere Referenz-Fixtures und Ende-zu-Ende-Demodaten.

## Experimentelle Erweiterungen (Stand 26.12.2026)

- **SAM 3 / visuelle Teilmotivsuche:** explorativer Vollauf (1.898 Bilder),
  separate SAM-Rohdatenhaltung, GND-Vektorisierung, hybride Kandidatensuche und
  Pilot 09 abgeschlossen. [Aktueller Befund und entschiedene Zielpipeline](SAM3_PILOT_2026-12-21.md#operativer-stand-und-richtungsentscheidung--26122026-pilot-09-abgeschlossen):
  Originalmotiv + Gemma ohne umfangreichen Objektkontext, Qwen-Referee,
  versionsgebundene Deduplizierung und Checkpoints. Umsetzung und Regressionstest
  ausstehend; nach fachlicher Validierung kontrollierter Gesamtimport in die
  separate SAM-Datenhaltung. Keine produktive Integration. Vorläufig zugunsten
  des parallel laufenden Pose-Estimation-Piloten zurückgestellt.
- Knowledge Graph / GraphRAG: getrennte, provenance-tragende Projektion von
  expliziten Daten und KI-Anreicherungen als zusätzlicher Retrieval-Pfad;
  graphgestützte Suche und agentische Orchestrierung gesondert evaluieren.
  Die Referenzinstallation arbeitet mit einer separaten CIDOC-CRM-orientierten
  Graphprojektion; sie ist kein Bestandteil des öffentlichen Core-Workflows.
- ColBERT / Late Interaction: späterer Versuch für zusätzliche Textquellen
  und feinere Passage-Repräsentationen, kein aktueller Produktionspfad.
