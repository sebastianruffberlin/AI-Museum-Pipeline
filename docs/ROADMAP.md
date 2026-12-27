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

## Experimentelle Erweiterungen – priorisierte Roadmap (Stand 27.12.2026)

Die nachfolgende Reihenfolge betrifft die experimentelle Weiterentwicklung; die
Release-Aufgaben oben bleiben bestehen. Details, Modellkandidaten, ursprüngliche
Nummern und alle zurückgestellten Vorschläge:
[Neupriorisierung und fachliche Use Cases](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#verbindliche-fachliche-neupriorisierung--27122026).
Priorisierung ist keine automatische Produktions- oder Compute-Freigabe.

### Rang 1 – SAM3 und vier abgeleitete Verfahren: Forschung weitgehend abgeschlossen, Integration offen

- **SAM 3 / visuelle Teilmotivsuche:** explorativer Vollauf (1.898 Bilder),
  separate SAM-Rohdatenhaltung, GND-Vektorisierung, hybride Kandidatensuche und
  Pilot 09 abgeschlossen. [Aktueller Befund und entschiedene Zielpipeline](SAM3_PILOT_2026-12-21.md#operativer-stand-und-richtungsentscheidung--26122026-pilot-09-abgeschlossen):
  Originalmotiv + Gemma ohne umfangreichen Objektkontext, Qwen-Referee,
  versionsgebundene Deduplizierung und Checkpoints. Umsetzung und Regressionstest
  ausstehend; nach fachlicher Validierung kontrollierter Gesamtimport in die
  separate SAM-Datenhaltung. Keine produktive Integration. Iconclass bleibt eine
  optionale, noch zu evaluierende Ergänzung (kein eigener neuer Pilot).
- **Pose Estimation:** POSE_01/02 experimentell ausgewertet; RTMW-M als
  Arbeitskandidat, fachliche Validierung und Datenvertrag für Keypoints und
  Haltungen offen.
- **Human-Object Interaction (HOI-01):** technischer Pilot abgeschlossen;
  PViC als Arbeitskandidat, SL-HOI selektiv; optionaler Recherche-/Relationskanal,
  keine Produktionsfreigabe.
- **Scene Graph Generation (SGG-01):** Pilot durchgeführt; RelateAnything ViT-S/16 als CPU-Arbeitskandidat,
  geometrische und semantische Relationen getrennt prüfen; keine Produktionsfreigabe.
- **Visual Feature Matching (VFM01–03):** VFM01/02 und VFM03 ausgewertet; sieben vollständige Einzelarme, vier Fusionen,
  DINOv3-S primär, DINOv3-L selektiv, SigLIP2 semantisch separat. SigLIP2-Giant
  bewusst nicht fortgesetzt; VFM03 nur Retrieval. Offenes Validierungs-/Integrationsgate: ursprüngliche Ganzbild-Vektoren
  DINOv3/SigLIP2 vs. SAM3-Motivausschnitte vs. Kombination, mit vergleichbarer
  geometrischer Verifikation und Kandidatenbudget. Identische Motiv-, Objekt-,
  Vorlagen- und Ortsbeziehungen sowie Fehlmatches und Aufwand vergleichen;
  keine pauschale Notwendigkeit von SAM3 voraussetzen.

Pilotbefunde, offene Gates und Anschlussentscheidungen siehe
[SAM3-Pilotbericht](SAM3_PILOT_2026-12-21.md). Gemeinsames versioniertes
Datenmodell, SAM-A+B-Pipeline, vier optionale Module, Regression und kontrollierter
Integrationslauf sind ein separater Implementierungsblock. Keine neue Modellrunde
vorgesehen. Forschung zunächst mit Rang 2 auf der normalen CPU-Orchestrator-Instanz;
keine zusätzlichen Netcup-/GPU-Läufe.

### Rang 2 – Entitätserschließung (Personen/Organisationen, Orte, Datierungen)

Bestehende CIDOC-CRM-kompatible ereignisorientierte Wissensstruktur erweitern.
[ENT_00 Bestandsaufnahme und ENT_01 Datierungspilot](ENT_PILOT_2026-12-27.md)
abgeschlossen (1.898 eindeutige Objekte). Sechs fachliche Use Cases:

1. **Nächster Forschungsblock (2.1):** Vorhandene Akteursentitäten harmonisieren,
   deduplizieren und GND-referenzieren (Python/OpenRefine, ggf. Splink).
2. **2.2 Forschungsphase abgeschlossen (ENT_01A/B):** Python-Regeln primär für
   strukturierte Datierungen. 692/692 nichtleere Slots der 622 unterschiedlichen Rohwerte im Pilot
   syntaktisch aufgelöst nach Ergänzung der Monatsregel; 1.232/1.244 vergleichbare
   Jahresgrenzen gleich, übrige 12 innerhalb der vorhandenen Intervalle. Original,
   Granularität, Unsicherheit und Ereignisbezug erhalten. Keine automatische
   Verengung; externe Validierung und produktive Implementierung offen.
3. Vorhandene Orte harmonisieren, präzisieren und mit GeoNames/GND abgleichen.
4. Entity Recognition (GLiNER2 und HeidelTime für Fließtexte): 4a Museumsmetadaten,
   4b Museums- plus KI-Metadaten, 4c verknüpfte weiterführende Text-/RAG-Quellen
   (zunächst Website-Texte). Keine Textinferenz in ENT_01 ausgeführt.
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

### Rang 6 – Provenienzkette und Objektbiografien

Besitz- und Eigentumswechsel, Erwerb, Transfer und weitere Stationen aus vorhandenen
Quellen extrahieren, chronologisch und objektübergreifend verknüpfen. Quellenbelege,
Rollen, Unsicherheit und Lücken explizit erhalten; keine unbelegte Besitzbehauptung.

### Rang 7 – Zeitzeugenaussagen mit Sammlungsobjekten verknüpfen

Vorhandene passende Aussagen finden und Objekt mit konkreter Quellenpassage bzw.
Audio-/Video-Zeitmarke verbinden; thematische Nähe von belegtem Objektbezug trennen.

### Rang 8 – Vollständigkeitsprüfung (Python / OpenRefine)

Feldabdeckung, Pflicht-/Kontextfelder, leere Listen und Platzhalter, Dubletten und
formale Konsistenz auf Datensatz- und Sammlungsebene messen. Sammlungsbezogene
Regeln und prüfbare Befunde, keine automatischen Quelldatenänderungen.

### Rang 9 – Logische und semantische Prüfung (LLM)

Datensätze und Sammlungszusammenhänge auf Widersprüche, unplausible Angaben,
Rollen-/Ereigniskonflikte und Inkonsistenzen prüfen. Belege, Unsicherheit und
Review-Status speichern; LLM-Befund ist kein gesicherter Fehlernachweis.

### Rang 10 – Gegenwartsbezug

Historische Sammlungsobjekte mit heutigen Fragen, Debatten und Entwicklungen
in nachvollziehbarer Weise verbinden. Historische Evidenz und gegenwärtige
Interpretation trennen; Bezüge nicht aus bloßer Ähnlichkeit behaupten.

### Rang 11 – Lebenswelt und Alltag

Objekte über historische Lebenswelten, Alltagspraktiken und menschliche
Erfahrungszusammenhänge erschließen. Quellenbasierte Kontextualisierung,
dargestellte Praxis und Interpretation unterscheiden.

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

Ränge 6–9 in der Reihenfolge der besprochenen Ergänzungen eingeordnet; 10 und 11
explizit benannt. Für Ränge 6–11 noch keine Modell- oder Compute-Freigabe.

Weitere Vorschläge sind dokumentiert, aber zurückgestellt:
[Recherche-Backlog](ANALYSIS_MODULE_POTENTIALS_2026-12-24.md#zurückgestellt-keine-neue-eigenständige-pilotpriorität).
