## 1 allgemein
010 -- GIT --
020 gitok pull                                      # START Sobald ich mich an den PC setze
030 gitok fetch                                     # ENDE1 Bevor ich den PC verlasse (prüft Git status)
050 git add -A && git commit -m "…" && git push     # ENDE2: in jedem Repo, das gitok meldet
051 git diff --staged                               # vor dem Commit nochmal draufschauen
060 -- GIT Problems --
070 git pull → git push                             # Push abgelehnt -> PROBLEM1: der Server war neuer
080 git stash → git pull → git stash pop            # PROBLEM2: pull geht nicht wegen lokaler Änderungen
090 git add datei · git stash drop                  # PROBLEM2: Konflikt im vscode lösen und DANN Befehle
100 -- PROTOTYING/SANDBOX/KILLME --
110 killme js [name]                                # erstellt Testbereich für JS im aktuellen Ordner, README enthält Tipps (TBD für php und c# auch einrichten!)
120

## 2 JS
010 TBD

## 3 Linux
010 cat -- --this\ file | cat ./"--this file"       # escaping techniques

## 4 web
010 -- W3M (Textbrowser) --
020 w3m lite.duckduckgo.com/lite/                   # Suche ohne JavaScript (Google geht nicht)
030 w3m "lite.duckduckgo.com/lite/?q=wort+wort"     # direkt suchen
040 U · Shift+B · s                                 # neue Adresse · zurück · Liste offener Seiten
050 Tab · Enter                                     # nächster Link/Feld · öffnen (Feld: unten tippen)
060 / wort · n                                      # auf Seite suchen = Sidebar überspringen · weiter
070 Leertaste · b · J / K                           # Seite vor · zurück · zeilenweise
080 c · u · v                                       # Adresse Seite · Adresse Link · HTML-Quelltext
090 Shift+M · H · q y                               # in Firefox öffnen · Hilfe (raus: Shift+B) · beenden
100 de.m.wikipedia.org · text.npr.org               # textfreundliche Seiten

## 5 nethack
010 h j k l · y u b n                               # gehen ← ↓ ↑ → · diagonal ↖ ↗ ↙ ↘ (Shift = laufen)
020 < > · . · s                                     # Treppe hoch/runter · 1 Zug warten · suchen (Geheimtüren)
030 , · d · i                                       # aufheben · ablegen · Inventar
040 w · W · T · P · R                               # Waffe nehmen · anziehen · ausziehen · Ring an · ab
050 e · q · r · z · a                               # essen · trinken · lesen · Zauberstab · benutzen
060 t · f · Q                                       # werfen · schießen · Munition wählen
070 o · c · Strg+D                                  # Tür öffnen · schließen · treten (verschlossen)
080 ; · : · Strg+P                                  # Symbol erklären · was liegt hier · alte Meldungen
090 #pray · E- Elbereth                             # beten (Notfall, selten!) · Elbereth in Staub = Monster fliehen
100 Strg+X · S · Esc                                # Charakter · speichern + beenden · abbrechen
110 NIE: unbekannte Leichen essen · Cockatrice anfassen · zu oft beten

## 7 HOTKEYS
190 Win+Shift+Bild↓ / Bild↑                         # cheat: nächstes / voriges Blatt
200 Win+D                                           # Desktop zeigen (cheat lesen) · nochmal = Fenster zurück
210 cheat show [blatt]                                    # direkt zu Blatt 3 (Terminal)
220 Alt+1…9                                         # tmux: Fenster wählen
230 Alt+← / Alt+→                                   # tmux: Fenster verschieben
240 Alt+↑ / Alt+↓                                   # tmux: Bereich wechseln (reihum)
250 Alt+t / Alt+w                                   # tmux: neues Fenster / schließen
260 Alt+s / Alt+v                                   # tmux: teilen untereinander / nebeneinander
270 Alt+Shift+S / Alt+Shift+V                       # tmux: Stand speichern / laden
280 F12                                             # Yakuake ein-/ausklappen
290 Strg+Tab / Strg+Shift+Tab                       # Yakuake: Tab vor / zurück
300 FREI LASSEN: Strg+←/→ = Wortsprung in bash/nano · Bild↑/↓ = scrollen in nano/less
310 BELEGT (KDE): Win+1…9 Programme · Win+F1–F4 Desktops · Win+Bild↑/↓ max/min · Win+Shift+←/→ anderer Bildschirm
320 BELEGT (Yakuake): Alt+Shift+Pfeile = Fenstergröße · noch frei: Alt+Bild↑/↓, Alt+Shift+1…9

## 8 TOOLS
010 CHEAT
011 cheat [blatt] add 'befehl # erklärung'          # neuer Eintrag (ohne Trenner = Notiz)
020 cheat [blatt] rm [nummer] · cheat undo          # löschen · letzte Änderung zurück
030 cheat nano · cheat kate                         # bearbeiten (Terminal · grafisch), danach wird synchronisiert
040 cheat off · cheat refresh -f                    # alter Hintergrund · cheat wieder an
