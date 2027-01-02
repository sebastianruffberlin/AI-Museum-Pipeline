# Betriebshandbuch – Experimentierbetrieb

## Rollen und Grenzen

Projektverantwortlicher/Betreiber führt auf seinen Hosts die Befehle aus und
bestätigt Freigaben. Assistent erstellt Pakete, lokale Tests, Startanleitungen,
interpretiert Logs und Ergebnisarchive, aktualisiert den Arbeitsbranch.
Kein vorausgesetzter SSH- oder Datenbank-Livezugriff des Assistenten. Keine
Weitergabe von Secrets, Objektrohtexten, internen Zugangsdaten, IPs oder
privaten Artefakten in den öffentlichen Branch.

Hetzner: Orchestrierung, PG, OpenSearch (sechs Indizes), GL2/SBB, Lookup,
Offline-Merge; zuletzt 2 vCPU/22 GiB und Root ca. 91 %, kein Beleg für aktives
Swap-I/O in der letzten Stichprobe. Netcup: EPYC 16 Kerne/62 GB,
llama.cpp CPU-Inferenz (QA meist 12 Threads, ctx 12288), Modellcache und
private Ergebnisarchive. H100 ist ein separates historisches Referenzdeployment.
Aktuelle Host-/Servicezuordnung, Qdrant/Neo4j und Plattenstand per Inventur
erheben. Keine Caches auf Verdacht löschen.

## Transfer (Windows, Win+R / PuTTY)

Vor dem Start: lokales ZIP muss existieren, Hash prüfen. Betreiber verwendet
seine bestehenden SSH-Aliase `hetzner` und `netcup`. Generische Vorlagen
(Platzhalter tatsächlich ersetzen; keine Secrets im Kommando):

```text
"C:\Program Files\PuTTY\pscp.exe" "C:\Users\<USER>\Downloads\<PAKET>.zip" root@hetzner:<UPLOAD_DIR>/
"C:\Program Files\PuTTY\pscp.exe" "C:\Users\<USER>\Downloads\<PAKET>.zip" root@netcup:<UPLOAD_DIR>/
"C:\Program Files\PuTTY\pscp.exe" root@netcup:<RESULT_PATH> "C:\Users\<USER>\Downloads\"
"C:\Program Files\PuTTY\putty.exe" -ssh root@netcup
```

Private, konkrete Pfade stehen im Betreiberblatt/Artefaktarchiv. Ohne
vorhandenes ZIP keine weiteren Startbefehle. Transfer ist erst abgeschlossen,
wenn das Ziel mit `ls -lh` und `sha256sum` bestätigt ist. Download in den
Projektchat und Hash gegen Betreiber-RESULT prüfen.

## Start und Überwachung

1. Bestehende Prozesse und tmux-Sessions prüfen. `log` ist der gewünschte
   Kurzbefehl (Hetzner beobachtet; Netcup-Installation noch zu verifizieren).
   `tmux ls`, `pgrep -af <runner>`, `stat <log>` und
   `tail -n 40 <log>` ergänzen. Keine Prozessargumente mit Secrets teilen.
2. Paket und Quellenhash prüfen, in eindeutigen Ordner entpacken; Tests des
   konkreten Pakets ausführen. Fail-fast (`set -euo pipefail`), kein Start
   aus falschem Verzeichnis. Existierenden Laufpfad bei Resume bewahren.
3. Nur mit freigegebenem Modell und exklusiven Locks starten. QA, SAM und
   sonstige Runner dürfen nicht gleichzeitig dieselben CPU-/LLM-Ressourcen
   nutzen. Gemeinsame Locks UND aktive Container/Prozesse prüfen.
4. tmux mit eindeutigem Namen und `set -o pipefail; bash run.sh 2>&1 | tee -a ...`.
   Log ansehen mit `log` bzw. `tail -F`. Ctrl+C in einem separaten tail
   beendet die Anzeige; im Runner-Terminal kann es den Lauf beenden.
5. Status `COMPLETE`/ `COMPLETE_WITH_EXCLUSIONS`/ `PARTIAL` aus Manifest
   und Ergebnisarchiv lesen, nicht allein aus Fortschritt. ZIP-Integrität,
   SHA, Sollmatrix, Ausschlussliste und Quellhash prüfen; Bericht fortschreiben.

## QA11–16 konkret (wiedergewonnener Originalrunner, nicht live geprüft)

Run-ID `obj_qa11_16_01`, Paket `OBJ_QA11_16_AIO.zip`, private Referenz
QA11_16_NETCUP. Exakter Code im privaten Experimentarchiv. `bash run.sh --plan`
prüft Paket/Quellen ohne Inferenz. `bash run.sh` ist der volle Standardauftrag.
**Nicht jetzt ausführen**, solange der alte Lauf unbekannt oder aktiv ist.

Runwrapper sperrt erst run.lock, dann gemeinsamen Prepare-Lock (max 120 s)
und lokalen Inferenzlock, prüft zusätzlich llama-server-Prozess; keine
Modell-Downloads. Der Runner lädt vorhandenes gepinntes Docker-Image und
QA03–08-Gewichtsmanifeste. Je Arm/Dimension unveränderliches manifest.json;
je Objekt obj_NN.json, atomar geschrieben, enthält Inventarnummer und
Manifest-SHA; beim Resume werden Inhalt und technischer Status neu validiert.
Bei Transportfehler partielle Zusammenfassung/Archiv; gleicher Befehl nur
nach bestätigtem Abbruch, identischem Paket, Eingabe, Modell, Parametern
und Lockfreiheit. Bereits gespeicherte technische Ausschlüsse nicht
stillschweigend wiederholen. Optionales --arms/--dimensions ist eine
separate Planung, nicht als voller Standardlauf ausweisen.

Standard 140 Objektaufrufe und initial drei Smokes bei drei geladenen
Modellen. Resume kann weitere Smokes verursachen. Vollständigkeit pro
Dimension/Arm, nicht nur globalem ZIP-Status, prüfen.

## Handover-Inventur (nur lesend)

`tools/handover_inventory.py` als Datei auf den Host übertragen. Benötigt
Python 3.11+, keine Installation. Beispiel:
```bash
python3 handover_inventory.py --host hetzner --root "$DATA_ROOT" --root "$PACKAGE_ROOT" --postgres --out "$DATA_ROOT/HANDOVER_HETZNER_01.json"
python3 handover_inventory.py --host netcup --root "$DATA_ROOT" --root "$MODEL_ROOT" --out "$DATA_ROOT/HANDOVER_NETCUP_01.json"
```
Variablen vorher setzen. Ausgabe nur privat austauschen.
PostgreSQL liest ausschließlich information_schema im READ ONLY-Transaction,
via vorhandener lokaler Authentifizierung; OpenSearch nur Mappings,
Qdrant nur Collection-Namen. Kein Zeilenexport, kein Netzwerk außerhalb
localhost. Keine Vollhashes großer GGUFs, zur Verifikation vorhandene
Gewichtsmanifeste vergleichen. Scan begrenzt, fehlende Pfade/Fehler explizit.
Kein Root-Aufräumen oder Restart.

## Externe Dienste und Freigabe

Default: lokale Verarbeitung. Keine neuen OpenRouter/API-Kosten ohne
explizite Freigabe zu Zweck, Datensatz, Provider, Retention und Budget.
Vergangene Freigaben gelten nicht automatisch für neue Daten. Externe
Blindvergleiche nur in ausdrücklich autorisierten Chats, ohne Web/Tools,
keine Übernahme in Produktionsdaten. Datenklasse/Freigabe privat notieren.
Unbekannte Freigabe bedeutet nicht übermitteln. Keine Rohdaten in Git.
