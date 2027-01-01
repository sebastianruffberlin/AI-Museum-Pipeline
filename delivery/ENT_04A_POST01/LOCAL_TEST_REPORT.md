# Lokaler Befund 01.01.2027

- 5/5 native Unit-/Integrationstests, pyahocorasick 2.3.1.
- Echtes privates FULL01-Archiv: SHA256 der Datei entities.jsonl entspricht dem festen Eingabegate; 1.898 Objekte, 76.153 Einträge, 21.895 eindeutige normalisierte Oberflächen.
- Vollständiger lokaler Durchlauf auf diesen echten NER-Daten gegen vier ausschließlich synthetische Mini-Kataloge: COMPLETE, ZIP-CRC geprüft. Anschließend für jedes Objekt alle ursprünglichen Felder und jede Entität nach Entfernen ausschließlich des neuen gnd_evidence-Feldes exakt mit dem Input verglichen: alle 76.153 unverändert.
- Kein GND-Vollscan; keine realen GND-Trefferzahlen oder fachliche Qualität abgeleitet. Keine Daten oder Rohbefunde im öffentlichen Repo. Keine DB- oder Netzoperationen des Runners.
