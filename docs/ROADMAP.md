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

## Experimentelle Erweiterungen – priorisierte Roadmap (Entscheidung 27.12.2026)

Die nachfolgende Reihenfolge betrifft die experimentelle Weiterentwicklung; die
Release-Aufgaben oben bleiben bestehen. Details, Modellkandidaten, ursprüngliche
Nummern und alle zurückgestellten Vorschläge:
[Neupriorisierung und fachliche Use Cases](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#verbindliche-fachliche-neupriorisierung--27122026).
Priorisierung ist keine automatische Produktions- oder Compute-Freigabe.

### Rang 1 – Fünf bereits begonnene Entwicklungsstränge abschließen und bei bestandenem Gate integrieren

- **SAM 3 / visuelle Teilmotivsuche:** explorativer Vollauf (1.898 Bilder),
  separate SAM-Rohdatenhaltung, GND-Vektorisierung, hybride Kandidatensuche und
  Pilot 09 abgeschlossen. [Aktueller Befund und entschiedene Zielpipeline](SAM3_PILOT_2026-12-21.md#operativer-stand-und-richtungsentscheidung--26122026-pilot-09-abgeschlossen):
  Originalmotiv + Gemma ohne umfangreichen Objektkontext, Qwen-Referee,
  versionsgebundene Deduplizierung und Checkpoints. Umsetzung und Regressionstest
  ausstehend; nach fachlicher Validierung kontrollierter Gesamtimport in die
  separate SAM-Datenhaltung. Keine produktive Integration. Iconclass bleibt eine
  optionale, noch zu evaluierende Ergänzung (kein eigener neuer Pilot).
- **Pose Estimation:** experimenteller Pilot begonnen; fachliche Eignung und
  Datenvertrag für Keypoints und Haltungen evaluieren.
- **Human-Object Interaction (HOI-01):** technischer Pilot abgeschlossen;
  optionaler Recherche-/Relationskanal, keine Produktionsfreigabe.
- **Scene Graph Generation (SGG-01):** Pilot durchgeführt; geometrische und
  semantische Relationen getrennt prüfen; keine Produktionsfreigabe.
- **Visual Feature Matching (VFM01–03):** VFM01/02 ausgewertet, VFM03 ist
  Retrieval-Vergleich (laut Anwender Lauf in Arbeit; Serverstatus nicht
  unabhängig geprüft). Ergänzende Ablation: ursprüngliche Ganzbild-Vektoren
  DINOv3/SigLIP2 vs. SAM3-Motivausschnitte vs. Kombination, mit vergleichbarer
  geometrischer Verifikation und Kandidatenbudget. Identische Motiv-, Objekt-,
  Vorlagen- und Ortsbeziehungen sowie Fehlmatches und Aufwand vergleichen;
  keine pauschale Notwendigkeit von SAM3 voraussetzen.

Pilotbefunde, offene Gates und Anschlussentscheidungen siehe
[SAM3-Pilotbericht](SAM3_PILOT_2026-12-21.md).

### Rang 2 – Entitätserschließung (Personen/Organisationen, Orte, Datierungen)

Bestehende CIDOC-CRM-kompatible ereignisorientierte Wissensstruktur erweitern.
Sechs fachliche Use Cases:

1. Vorhandene Akteursentitäten harmonisieren, deduplizieren und GND-referenzieren.
2. Vorhandene Datierungen normalisieren (HeidelTime und eigene Regeln,
   Granularität und Unsicherheit erhalten).
3. Vorhandene Orte harmonisieren, präzisieren und mit GeoNames/GND abgleichen.
4. Entity Recognition: 4a Museumsmetadaten, 4b Museums- plus KI-Metadaten,
   4c verknüpfte weiterführende Text-/RAG-Quellen (zunächst Website-Texte).
5. KI-gestützte Identifikationshypothesen: 5a Reasoning/Recherche,
   5b spezialisierte Modelle (einschließlich visueller Datierung),
   5c sammlungsinterner Abgleich.
6. Ereignisse, Rollen und Beziehungen erkennen, belegen und CIDOC-CRM-kompatibel
   verknüpfen; Rückkopplungen in 1–5 statt rein linearem Abschluss.

Bestand bereinigen (OpenRefine als möglicher Einstieg für 1–3), Wissen erkennen,
Hypothesen gewinnen, Beziehungen prüfen; Quellen, Originalangaben und
KI-Hypothesen getrennt erhalten. Keine automatische Zusammenführung oder
Produktivänderung. [Ausführlicher Daten- und Methodenrahmen](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#rang-2-entitätserschließung-und-cidoc-crm-kompatible-ereignisse).

### Rang 3 – Visuelle Ortserkennung

Spezialisierte VFM-Erweiterung mit bereits lokalisierten historischen Bildern
und ggf. weiteren georeferenzierten Referenzen; Ortsidentifikation als
überprüfbare Hypothese. Synergien mit Rang 2, Use Cases 5b/5c.

### Rang 4 – Objektzählung

CountGD gegen deduplizierte SAM-Instanzen prüfen (Personen, Fahrzeuge, weitere
Motive; Fehler bei Überdeckung und kleinen Details).

### Rang 5 – Kleidungsanalyse

Explorativer Test historischer Kleidung und Attribute mit spezialisierten
Modellen; Eignung für historische Medien und Trainingsdomänen prüfen.

### Danach – zusätzliche Suchpfade

- **Knowledge Graph / GraphRAG:** getrennte, provenance-tragende Projektion von
  expliziten Daten und KI-Anreicherungen als zusätzlicher Retrieval-Pfad;
  graphgestützte Suche und agentische Orchestrierung gesondert evaluieren.
  Die Referenzinstallation arbeitet mit einer separaten CIDOC-CRM-orientierten
  Graphprojektion; sie ist kein Bestandteil des öffentlichen Core-Workflows.
- **ColBERT / Late Interaction:** zusätzlicher Versuch für Textquellen und
  feinere Passage-Repräsentationen, ggf. BGE-M3-Mehrvektoren als Baseline.
  Kein aktueller Produktionspfad; nicht mit visueller Dokumentvektorisierung
  verwechseln.

Weitere Vorschläge sind dokumentiert, aber zurückgestellt:
[Recherche-Backlog](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#zurückgestellt-keine-neue-eigenständige-pilotpriorität).
