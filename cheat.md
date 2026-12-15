## 1 allgemein
010 cheat add 'befehl # erklärung' # neuer Eintrag (ohne Trenner = Notiz)
020 cheat rm 7 · cheat undo # löschen · letzte Änderung zurück
030 cheat nano · cheat kate # bearbeiten (Terminal · grafisch), danach wird synchronisiert
040 cheat off · cheat refresh -f # alter Hintergrund · cheat wieder an
050 gitok -f # AUFSTEHEN 1: was ist wo offen?
060 git add -A && git commit -m "…" && git push # AUFSTEHEN 2: in jedem Repo, das gitok meldet
070 gitok pull # HINSETZEN: alles holen, BEVOR du was änderst
080 push abgelehnt → git pull → git push # der Server war neuer
090 git stash → git pull → git stash pop # pull geht nicht wegen lokaler Änderungen
100 Konflikt: Marker <<< === >>> löschen, beide Seiten behalten # dann git add datei · git stash drop
110 git diff --staged # vor dem Commit nochmal draufschauen
120 FD: cd ~/git/alpine-status-board && npm run dev # Vite → localhost:5173 (fd_router gleich)
130 npm run dev -- --host # Vite im LAN (Test am Handy)
140 BD: cd ~/git/portfolio && composer run dev # Laravel + Vite → localhost:8000
150 BD: cd ~/git/book-reviews && composer run dev # Livecoding (artisan serve) → localhost:8000
160 CMS: cd ~/git/sites/chris_static && ./build.sh # src → public bauen
170 CMS: npx browser-sync public -w # Live-Reload-Server (im Projektordner)
180 AoC: npm test · npm run dev # vitest · node --watch index.js

## 2 bd

## 3 fd

## 4 cms

## 5 wo

## 6 sdp

## 7 hotkeys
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
