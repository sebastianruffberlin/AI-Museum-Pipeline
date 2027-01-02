# Verbindliche Entscheidungen und abgelöste Pläne

Stand 02.01.2027. Grundsatzentscheidungen aus Betreiberanweisungen; die
Qualitätsgrenzen bleiben auch bei pragmatischer Freigabe bestehen.

| Zeitpunkt | Entscheidung | Grund / Grenze | Quelle |
|---|---|---|---|
| 30.–31.12. | SILVER100 statt weiterer Gold-/BENCH100-Voraussetzung für Pilot | Anwender will zügig extrahieren, ohne menschliche Annotation und übermäßige Validierung. KI-Maßstab ist keine Wahrheit, keine Präzisionsfreigabe. BENCH100 ausgefallen, nicht als erledigt führen; später nur bei definiertem Nutzen. | [Status 01.01.](ENT_STATUS_2027-01-01.md), [Final](ENT_STATUS_2027-01-02_FINAL.md) |
| 31.12. | GL2 alle Labels, SBB, Straßen, begrenzter lokaler Gemma-Zweitpass | Kosten/Nutzen als Arbeitswahl, keine kontrollierte Gold-Rangfolge; keine in-sample Klassenschwellen. | Final |
| 01.–02.01. | 2.4b sechs Quellen; Qwen3.6-MoE statt laufender Gemma12B | Master und Rohcaptions bewahren Nennungen, Transkription separat, Themengründe nur Kontext. Keine freie Wiederextraktion GND-Keywords/Projektionen/Machine Heart. MoE wegen Durchsatz; kein Qualitätsäquivalenznachweis. | [Quellen](ENT_04B_QUELLEN_AUDIT_2027-01-01.md), Final |
| 02.01. | Exact-first über vorhandenes OpenSearch/PG; kein neuer Namensdienst, keine Agentenschleife | Infrastrukturtest zeigt vorhandene Funktion, zusätzlicher Dienst ohne Engpass unnötig. Aho-Corasick für unbekannte Textstellen, Hashmap für bekannte Oberflächen. | Final |
| 02.01. | POST01 kein aktueller Ausführungsauftrag | Lokaler Teststand erhalten; LINK04 erledigte exakten Snapshot-Abgleich mit anderer Methode, LINK_FINAL01 eingefroren. Kein Vollscan belegt. Reaktivierung nur neuer konkreter Auftrag. | [POST01](../delivery/ENT_04A_POST01/README.md), Final; Statuspräzisierung im Handover |
| 02.01. | LINK_FINAL01 einfrieren | Zu geringer Zusatzgewinn für weitere Iteration; Kandidaten nicht verifiziert, keine neue Propagation. | Final |
| 02.01. | 2.4c pausieren | Anwender stellt Zusatztexte bewusst zurück, Fokus Plausibilitätsarbeit. Weitere fachliche Gründe nicht übermittelt; neuer Auftrag und Quellenvertrag zur Wiederaufnahme. | Final |
| 01.–02.01. | QA Qwen3.6 Standard, Qwen4 Vergleich, Muse gezielt | Speed/Qualität auf TOP10 explorativ; keine allgemeine Rangliste, QA03/04 pausiert, QA07 optional. | [QA](OBJ_QA11_16_METHOD_2027-01-02.md) |
| 02.01. | QA11–16 nur A, B/C nicht starten | dieselben zehn Objekte, sechs Dimensionen, fokussierter Vergleich; externe Stimmen kein Gold. | QA |
| 02.01. | main unverändert, Post01 Arbeitsbranch | explizite Branch-Grenze; künftig jede neue Änderung Commit + Bericht; Merge/Release nur ausdrückliche Freigabe. | [Handover](../HANDOVER.md) |

Historische Berichte sind Messprotokolle, keine neuen Aufträge. Bei Konflikten
hat STATUS.md für die Arbeitsfreigabe Vorrang. Die 78 Roadmap-IDs bleiben
unverändert, keine implizite Funktionsfreigabe.
