# cheat

Spickzettel als Desktop-Hintergrund auf **mango und jupiter** (ein Bild pro Bildschirm, in dessen Auflösung). Einträge stehen in `cheat.md`.

```bash
cheat                                  # Liste
cheat add 'befehl # erklärung'         # neuer Eintrag (ohne " # " = Notiz)
cheat rm 7                             # Eintrag 007 löschen
cheat undo                             # letzte Änderung zurück (nochmal = wieder her)
cheat nano                             # bearbeiten, nach Strg+X wird synchronisiert
cheat kate                             # grafisch bearbeiten, nach Schließen des Fensters synchronisiert
cheat off / cheat refresh -f           # alter Hintergrund / cheat wieder an (pro Rechner)
```

- Format: `007 befehl # erklärung`, getrennt beim **letzten** ` # `. Einfache Anführungszeichen verwenden.
- Jede Änderung: pull → ändern → commit → push → Bild hier und auf dem anderen Rechner (per SSH, sonst über den Timer).
- `render.py`: cheat.md → HTML → PNG per headless Chrome, zwei Spalten, Layout passt sich der Auflösung an.
- Timer (auf beiden Rechnern): `systemd/cheat-sync.timer` holt alle 2 Minuten Änderungen ab.

## Einrichten
```bash
git clone git@github.com:GrizzlyBear-dev/cheat.git ~/git/cheat
ln -s ~/git/cheat/cheat ~/.local/bin/cheat
# Timer:
systemctl --user link ~/git/cheat/systemd/cheat-sync.service ~/git/cheat/systemd/cheat-sync.timer
systemctl --user enable --now cheat-sync.timer
```
