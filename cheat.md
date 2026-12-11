## 1 allgemein
001 cheat add 'befehl # erklärung' # neuer Eintrag (ohne Trenner = Notiz)
002 cheat rm 7 · cheat undo # löschen · letzte Änderung zurück
003 cheat nano · cheat kate # bearbeiten (Terminal · grafisch), danach wird synchronisiert
004 cheat off · cheat refresh -f # alter Hintergrund · cheat wieder an
005 gitok -f # AUFSTEHEN 1: was ist wo offen?
006 git add -A && git commit -m "…" && git push # AUFSTEHEN 2: in jedem Repo, das gitok meldet
007 gitok pull # HINSETZEN: alles holen, BEVOR du was änderst
008 push abgelehnt → git pull → git push # der Server war neuer
009 git stash → git pull → git stash pop # pull geht nicht wegen lokaler Änderungen
010 Konflikt: Marker <<< === >>> löschen, beide Seiten behalten # dann git add datei · git stash drop
011 git diff --staged # vor dem Commit nochmal draufschauen
012 FD: cd ~/git/alpine-status-board && npm run dev # Vite → localhost:5173 (fd_router gleich)
013 npm run dev -- --host # Vite im LAN (Test am Handy)
014 BD: cd ~/git/portfolio && composer run dev # Laravel + Vite → localhost:8000
015 BD: cd ~/git/book-reviews && composer run dev # Livecoding (artisan serve) → localhost:8000
016 CMS: cd ~/git/sites/chris_static && ./build.sh # src → public bauen
017 CMS: npx browser-sync public -w # Live-Reload-Server (im Projektordner)
018 AoC: npm test · npm run dev # vitest · node --watch index.js

## 2 bd

## 3 fd

## 4 cms

## 5 wo

## 6 sdp

## 7 hotkeys
019 Win+Shift+Bild↓ / Bild↑ # cheat: nächstes / voriges Blatt
020 Win+D # Desktop zeigen (cheat lesen) · nochmal = Fenster zurück
021 cheat show 3 # direkt zu Blatt 3 (Terminal)
022 Alt+1…9 # tmux: Fenster wählen
023 Alt+← / Alt+→ # tmux: Fenster verschieben
024 Alt+↑ / Alt+↓ # tmux: Bereich wechseln (reihum)
025 Alt+t / Alt+w # tmux: neues Fenster / schließen
026 Alt+s / Alt+v # tmux: teilen untereinander / nebeneinander
027 Alt+Shift+S / Alt+Shift+V # tmux: Stand speichern / laden
028 F12 # Yakuake ein-/ausklappen
029 Strg+Tab / Strg+Shift+Tab # Yakuake: Tab vor / zurück
030 FREI LASSEN: Strg+←/→ = Wortsprung in bash/nano · Bild↑/↓ = scrollen in nano/less
031 BELEGT (KDE): Win+1…9 Programme · Win+F1–F4 Desktops · Win+Bild↑/↓ max/min · Win+Shift+←/→ anderer Bildschirm
032 BELEGT (Yakuake): Alt+Shift+Pfeile = Fenstergröße · noch frei: Alt+Bild↑/↓, Alt+Shift+1…9
