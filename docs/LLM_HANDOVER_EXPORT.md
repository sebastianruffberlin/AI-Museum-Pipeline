# Repository-Export für LLMs ohne ZIP-/GitHub-Zugriff

Aus einer autorisierten Git-Arbeitskopie (kein Internetzugriff im Exporter):
```bash
python tools/export_handover.py --ref HEAD --out handover_export
```
Oder --ref mit exaktem Commit. Der Zielordner muss neu sein. Die sechs
Markdown-Dateien enthalten je Pfad den originalen UTF-8-Text aus Git-Objekten
(nicht Working Tree), SHA-256, Bytezahl, Commit und Dateiregister. Standard
maximal 200.000 Bytes je Datei; größere Dateien (z.B. Farbnamen-JSON),
nicht-UTF8, Binärdateien, Symlinks und Submodule werden registriert, nicht
still ausgelassen. Bei Bedarf Grenzwert explizit erhöhen. Keine
unversionierten Dateien oder private Laufarchive werden eingesammelt.
Vor Upload an externes LLM auf Freigabe und Lesbarkeit achten.

Upload aller sechs Dateien in neuen Chat. Auftrag: nur diese Dateien
verwenden, Inhalt prüfen, aktuelle Arbeit, operative Datenlücken,
Entscheidungen, Reproduzierbarkeit und nächsten Schritt rekonstruieren.
Fehlende Inhalte explizit melden. Keine Änderung, keine Modellläufe.
