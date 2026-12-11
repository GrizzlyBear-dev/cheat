# cheat

Spickzettel-Blätter als Desktop-Hintergrund auf **mango und jupiter** (ein Bild pro Blatt und Bildschirm, in dessen Auflösung). Alles steht in **einer** Datei `cheat.md`, jedes Blatt beginnt mit `## N name`.

```bash
cheat [N]                              # Blatt anzeigen (ohne N: das gerade gezeigte)
cheat [N] add 'befehl # erklärung'     # neuer Eintrag (ohne " # " = Notiz)
cheat rm 7                             # Eintrag 007 löschen (egal auf welchem Blatt)
cheat undo                             # letzte Änderung zurück (nochmal = wieder her)
cheat [N] nano | kate                  # cheat.md bearbeiten (springt zu Blatt N), danach wird synchronisiert
cheat show N|next|prev                 # Blatt als Hintergrund zeigen
cheat sheets · cheat new 7 name        # Blätter auflisten · neues Blatt
cheat off / cheat refresh -f           # alter Hintergrund / cheat wieder an (pro Rechner)
cheat hotkeys [remove]                 # Tastenkürzel eintragen / austragen (wirkt nach Neuanmeldung)
```

**Tasten:** Win+Shift+Bild↓ / Bild↑ = nächstes / voriges Blatt · Win+Shift+1–9 = direkt zu Blatt N.

- Format in `cheat.md`:
  ```
  ## 1 allgemein
  001 gitok -f # Aufstehen: alles gepusht?
  ## 2 bd
  019 php artisan migrate:fresh --seed # DB neu
  ```
  Einträge: `007 befehl # erklärung`, getrennt beim **letzten** ` # `. Einfache Anführungszeichen verwenden. Nummern gelten über alle Blätter.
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
