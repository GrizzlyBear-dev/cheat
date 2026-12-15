## 1 allgemein
070 GIT
071 gitok pull # HINSETZEN: alles holen, BEVOR du was änderst
080 push abgelehnt → git pull → git push # der Server war neuer
090 git stash → git pull → git stash pop # pull geht nicht wegen lokaler Änderungen
100 Konflikt: Marker <<< === >>> löschen, beide Seiten behalten # dann git add datei · git stash drop
110 git diff --staged # vor dem Commit nochmal draufschauen
120 PROTOTYING/SANDBOX/KILLME
130 killme js [name] # erstellt Testbereich für JS

## 2 JS
010 TBD

## 7 HOTKEYS
190 Win+Shift+Bild↓ / Bild↑ # cheat: nächstes / voriges Blatt
200 Win+D # Desktop zeigen (cheat lesen) · nochmal = Fenster zurück
210 cheat show 3 # direkt zu Blatt 3 (Terminal)
220 Alt+1…9 # tmux: Fenster wählen
230 Alt+← / Alt+→ # tmux: Fenster verschieben
240 Alt+↑ / Alt+↓ # tmux: Bereich wechseln (reihum)
250 Alt+t / Alt+w # tmux: neues Fenster / schließen
260 Alt+s / Alt+v # tmux: teilen untereinander / nebeneinander
270 Alt+Shift+S / Alt+Shift+V # tmux: Stand speichern / laden
280 F12 # Yakuake ein-/ausklappen
290 Strg+Tab / Strg+Shift+Tab # Yakuake: Tab vor / zurück
300 FREI LASSEN: Strg+←/→ = Wortsprung in bash/nano · Bild↑/↓ = scrollen in nano/less
310 BELEGT (KDE): Win+1…9 Programme · Win+F1–F4 Desktops · Win+Bild↑/↓ max/min · Win+Shift+←/→ anderer Bildschirm
320 BELEGT (Yakuake): Alt+Shift+Pfeile = Fenstergröße · noch frei: Alt+Bild↑/↓, Alt+Shift+1…9

## 8 TOOLS
010 CHEAT
011 cheat add 'befehl # erklärung' # neuer Eintrag (ohne Trenner = Notiz)
020 cheat rm 7 · cheat undo # löschen · letzte Änderung zurück
030 cheat nano · cheat kate # bearbeiten (Terminal · grafisch), danach wird synchronisiert
040 cheat off · cheat refresh -f # alter Hintergrund · cheat wieder an
050 gitok -f # AUFSTEHEN 1: was ist wo offen?
060 git add -A && git commit -m "…" && git push # AUFSTEHEN 2: in jedem Repo, das gitok meldet
