# cheat

Spickzettel-Blätter als Desktop-Hintergrund auf **mango, jupiter und kiwi** (ein Bild pro Blatt und Bildschirm, in dessen Auflösung). Alles steht in **einer** Datei `cheat.md`, jedes Blatt beginnt mit `## N name`.

```bash
cheat [N]                              # Blatt anzeigen (ohne N: das gerade gezeigte)
cheat [N] add 'befehl # erklärung'     # neuer Eintrag (ohne " # " = Notiz)
cheat [N] add 25 'befehl # erklärung'  # Eintrag zwischen 020 und 030 einfügen
cheat [N] renum                        # Blatt neu in Zehnerschritten (wenn eine Lücke voll ist)
cheat [N] rm 10                        # Eintrag 010 löschen, z.B. cheat 2 rm 10
cheat undo                             # letzte Änderung zurück (nochmal = wieder her)
cheat [N] nano | kate                  # cheat.md bearbeiten (springt zu Blatt N), danach wird synchronisiert
cheat show N|next|prev                 # Blatt als Hintergrund zeigen
cheat sheets · cheat new 7 name        # Blätter auflisten · neues Blatt
cheat off / cheat on                   # alter Hintergrund / cheat wieder an (pro Rechner)
cheat hotkeys [remove]                 # Tastenkürzel eintragen / austragen (wirkt nach Neuanmeldung)
```

**Tasten:** Win+Shift+Bild↓ / Bild↑ = nächstes / voriges Blatt. Direkt springen: `cheat show N`.

- Format in `cheat.md`:
  ```
  ## 1 allgemein
  010 gitok fetch # Aufstehen: alles gepusht?
  ## 2 bd
  010 php artisan migrate:fresh --seed # DB neu
  ```
  Einträge: `010 befehl # erklärung`, getrennt beim **letzten** ` # `. Einfache Anführungszeichen verwenden. **Jedes Blatt hat eigene Nummern ab 010.** Ohne `N` gelten `add`, `rm` und `renum` für das gerade gezeigte Blatt.
- **Zehnerschritte** (wie bei BASIC): `010, 020, 030 …`, dazwischen bleibt Platz. Im Editor einfach eine Zeile **ohne Nummer** an die gewünschte Stelle schreiben, sie bekommt eine Nummer aus der Lücke (z.B. 025). Logik in `nummern.py`.
- Jede Änderung: pull → ändern → commit → push → Bilder hier und auf dem anderen Rechner (per SSH, sonst über den Timer).
- Welches Blatt gezeigt wird, merkt sich jeder Rechner selbst (`~/.local/state/cheat/current`).
- `render.py`: Blatt → HTML → PNG per headless Chrome, zwei Spalten, Reiterzeile oben rechts.
- Timer (auf beiden Rechnern): `systemd/cheat-sync.timer` holt alle 2 Minuten Änderungen ab.

## Einrichten
```bash
git clone git@github.com:GrizzlyBear-dev/cheat.git ~/git/cheat
ln -s ~/git/cheat/cheat ~/.local/bin/cheat
systemctl --user link ~/git/cheat/systemd/cheat-sync.service ~/git/cheat/systemd/cheat-sync.timer
systemctl --user enable --now cheat-sync.timer
cheat refresh -f && cheat hotkeys
```

> ⚠ `cheat hotkeys` schreibt nur in `~/.config/kglobalshortcutsrc` (mit Sicherung) und wirkt nach dem Neuanmelden.
> Die Laufzeit-Registrierung über kglobalaccel/D-Bus hat am 11.12. KWin abstürzen lassen, deshalb nicht so machen.
