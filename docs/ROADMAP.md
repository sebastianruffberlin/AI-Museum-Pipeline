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

## Experimentelle Erweiterungen (Stand 21.12.2026)

- **SAM 3 / visuelle Teilmotivsuche:** 50-Objekt-Pilot und Frontier-Vergleich
  abgeschlossen; [Pilotbefund und nächste Validierungsschritte](SAM3_PILOT_2026-12-21.md).
  Maskenqualität, Relevanz, Promptvarianten und lokale LLMs zuerst evaluieren;
  noch keine produktive Integration.
- Knowledge Graph / GraphRAG: getrennte, provenance-tragende Projektion von
  expliziten Daten und KI-Anreicherungen als zusätzlicher Retrieval-Pfad;
  graphgestützte Suche und agentische Orchestrierung gesondert evaluieren.
  Die Referenzinstallation arbeitet mit einer separaten CIDOC-CRM-orientierten
  Graphprojektion; sie ist kein Bestandteil des öffentlichen Core-Workflows.
- ColBERT / Late Interaction: späterer Versuch für zusätzliche Textquellen
  und feinere Passage-Repräsentationen, kein aktueller Produktionspfad.
