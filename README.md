# cheat

Spickzettel als Desktop-Hintergrund. Einträge stehen in `cheat.md`, angezeigt wird auf **mango**.

```bash
cheat                                  # Liste
cheat add 'befehl # erklärung'         # neuer Eintrag (ohne " # " = Notiz)
cheat rm 7                             # Eintrag 007 löschen
cheat undo                             # letzte Änderung zurück (nochmal = wieder her)
cheat nano                             # bearbeiten, nach Strg+X wird synchronisiert
cheat off / cheat refresh -f           # (mango) alter Hintergrund / cheat wieder an
```

- Format: `007 befehl # erklärung`, getrennt beim **letzten** ` # `. Einfache Anführungszeichen verwenden.
- Jede Änderung: pull → ändern → commit → push → Bild auf mango (per SSH, sonst über den Timer).
- `render.py`: cheat.md → HTML → PNG per headless Chrome (1920×1200, zwei Spalten).
- Timer auf mango: `systemd/cheat-sync.timer` holt alle 2 Minuten Änderungen ab.

## Einrichten
```bash
git clone git@github.com:GrizzlyBear-dev/cheat.git ~/git/cheat
ln -s ~/git/cheat/cheat ~/.local/bin/cheat
# nur auf mango:
systemctl --user link ~/git/cheat/systemd/cheat-sync.service ~/git/cheat/systemd/cheat-sync.timer
systemctl --user enable --now cheat-sync.timer
```
