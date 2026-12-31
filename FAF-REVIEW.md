# Entwicklung mit Claude Code und Codex

1. Auftrag gemeinsam abgrenzen. Im lokalen Zweig Basis-SHA, Ziel, erlaubte Dateien, Ausschlüsse und reproduzierbaren Test festlegen. Pro Datei nur ein Bearbeiter. Keine Zugangsdaten, privaten Chats oder Produktivdaten weitergeben.
2. Claude Code implementiert und Codex prüft, oder umgekehrt. Der Koordinator prüft den Umfang und erstellt einen lokalen Commit. Kein Push. Bei Claude Code kann das Codex-Plugin für das Review genutzt werden. Bei fehlendem Dateizugriff den vollständigen geprüften Diff samt nötigem Quelltext direkt an die zweite CLI übergeben und den Weg dokumentieren. Keine pauschale Sitzungsübertragung.
3. Der Prüfer nennt Commit, untersuchte Stellen, Fehler und reproduzierbare Gegenbeispiele. Gegen Auftrag, Constitution und Projektregeln prüfen. Fehlender Kontext, Timeout und bloße Zusammenfassungen bleiben offen. Bei behebbaren Befunden zurück zum Bearbeiter, bei Scope- oder Sicherheitsverstoß ablehnen. Nach jeder Änderung Test und Review wiederholen.
4. Der Koordinator führt die Tests aus und prüft die Belege. Im Projektstamm mit Python 3.11+ aufrufen, bei anderen Projekten den absoluten Pfad zum FAF-Skript einsetzen.

    python tools/check_pair.py ../receipt.json

Die JSON-Quittung liegt außerhalb des Repos. Beispiel mit Platzhaltern siehe unten. Die Pfade test_log und review_log sind relativ zur Quittung. In beiden Textbelegen steht die vollständige Revision als erste Zeile. Der Prüfer beginnt sein Urteil in der zweiten Zeile mit PASS als eigener Zeile und nennt direkt in der Folgezeile ohne Leerzeile die vollständige Revision im Befund. Der Testbeleg endet mit EXIT 0. Die Prüfung kontrolliert Zuordnung, Umfang und Aktualität. Sie authentifiziert keine Autoren und beurteilt keine inhaltliche Qualität. Nur nach Sichtprüfung der Belege dem Menschen vorlegen. Keine automatische Integration, kein Deployment und kein Ersatz für CI oder formale FAF-Evaluationen.

~~~json
{"base":"<Basis-SHA>", "head":"<Commit-SHA>", "files":["<Pfad>"], "author":"Claude Code", "reviewer":"Codex", "test_log":"test.txt", "review_log":"review.txt"}
~~~

Für die Abnahme den exakten Commit in einem sauberen Checkout prüfen. Bei lokalen Zusatzdateien einen separaten Checkout verwenden. Das Prüfsystem liegt im FAF-Repository unter tools/check_pair.py. Im jeweiligen Zielprojekt ausführen. Nur den tatsächlich geprüften Stand freigeben.

## Projektregeln

Integration auf develop. main bleibt der Freigabezweig. Bei reinen Prozessänderungen beide Einstiegspunkte und die Quittung prüfen. Bei Produktänderungen zusätzlich die betroffenen Anwendungstests ausführen. Keine Familiendaten weitergeben.


## GitHub

Im PR die Angaben aus der Vorlage nach lokaler Prüfung ausfüllen. FAF-Head ist die vollständige SHA des letzten PR-Commits. FAF-Author und FAF-Reviewer müssen Claude Code und Codex in unterschiedlicher Reihenfolge benennen. FAF-Review und FAF-Tests dürfen erst nach erfolgreicher Prüfung auf PASS gesetzt werden. Nach einem neuen Commit müssen beide Prüfungen erneut erfolgen. Die abschließende Entscheidung bleibt beim Menschen.

Der Job FAF handoff prüft bei Pull Requests die Angaben zur aktuellen Revision. Er bestätigt weder Identitäten noch die Echtheit der lokalen Belege. Auf dem Zielzweig prüft er die Einstiegspunkte und die Prüfsoftware. Die Durchsetzung vor dem Merge hängt vom Branchschutz ab. Lokaler Selbsttest mit python3 .github/faf_gate.py.
