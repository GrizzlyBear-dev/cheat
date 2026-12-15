#!/usr/bin/env python3
"""Nummern in cheat.md verwalten (Zehnerschritte wie bei BASIC). Wird von `cheat` aufgerufen.

  nummern.py next FILE                  nächster freier Zehner am Ende
  nummern.py place FILE BLATT NR TEXT   Eintrag nach Nummer einsortieren (BLATT "" = dort, wo die Nummer hingehört)
  nummern.py normalize FILE             Zeilen ohne Nummer bekommen eine, Leerzeilen aufräumen
  nummern.py renum FILE                 alles neu durchnummerieren
"""
import pathlib
import re
import sys

STEP, MAX = 10, 999
ENTRY = re.compile(r"^(\d{3})\s+(.*)$")
HEAD = re.compile(r"^## (\d+) ")


def die(msg):
    sys.exit(f"cheat: {msg}")


def num(line):
    m = ENTRY.match(line)
    return int(m[1]) if m else None


def read(path):
    """Zeilen ohne Leerzeilen. Überschriften bleiben, wie sie sind."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return [l if HEAD.match(l) else l.strip() for l in lines if l.strip()]


def write(path, lines):
    out = []
    for l in lines:
        if HEAD.match(l) and out:
            out.append("")
        out.append(l)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def next_num(used):
    top = max(used, default=0)
    n = (top // STEP + 1) * STEP
    if n > MAX:
        n = top + 1
    if n > MAX:
        die("keine Nummer mehr frei → cheat renum")
    return n


def normalize(lines):
    used = {num(l) for l in lines} - {None}
    out, i = [], 0
    while i < len(lines):
        if HEAD.match(lines[i]) or num(lines[i]) is not None:
            out.append(lines[i])
            i += 1
            continue
        j = i   # Block aufeinanderfolgender Zeilen ohne Nummer: i bis j
        while j < len(lines) and not HEAD.match(lines[j]) and num(lines[j]) is None:
            j += 1
        block = lines[i:j]
        hi = num(lines[j]) if j < len(lines) else None
        lo = num(out[-1]) if out else None
        ids = []
        if hi is not None:
            if lo is None:   # ganz oben im Blatt: bis zur nächstkleineren Nummer
                lo = max((u for u in used if u < hi), default=0)
            free = [n for n in range(lo + 1, hi) if n not in used]
            if len(free) >= len(block):
                ids = [free[(k + 1) * len(free) // (len(block) + 1)] for k in range(len(block))]
            else:
                print(f"⚠ keine Lücke vor {hi:03d} frei, Nummer kommt vom Ende → cheat renum", file=sys.stderr)
        for k, text in enumerate(block):
            n = ids[k] if ids else next_num(used)
            used.add(n)
            out.append(f"{n:03d} {text}")
        i = j
    return out


def place(lines, sheet, n, text):
    if not 1 <= n <= MAX:
        die(f"Nummer muss zwischen 1 und {MAX} liegen")
    for l in lines:
        if num(l) == n:
            die(f"{n:03d} ist schon belegt: {l}")
    cur, where = None, {}
    for i, l in enumerate(lines):
        m = HEAD.match(l)
        if m:
            cur = m[1]
        where[i] = cur
    if not sheet:
        ids = [(num(l), where[i]) for i, l in enumerate(lines) if num(l) is not None]
        below = [x for x in ids if x[0] < n]
        sheet = max(below)[1] if below else min(ids)[1] if ids else "1"
    idx = [i for i in where if where[i] == sheet]
    if not idx:
        die(f"Blatt {sheet} gibt es nicht")
    pos = next((i for i in idx if (num(lines[i]) or 0) > n), idx[-1] + 1)
    return lines[:pos] + [f"{n:03d} {text}"] + lines[pos:]


def renum(lines):
    lines = normalize(lines)
    count = sum(num(l) is not None for l in lines)
    step = next((s for s in (10, 5, 2, 1) if count * s <= MAX), None) or die("zu viele Einträge")
    out, n = [], 0
    for l in lines:
        m = ENTRY.match(l)
        if m:
            n += step
            l = f"{n:03d} {m[2]}"
        out.append(l)
    return out


def main():
    cmd, path = sys.argv[1], pathlib.Path(sys.argv[2])
    lines = read(path)
    if cmd == "next":
        print(f"{next_num({num(l) for l in lines} - {None}):03d}")
    elif cmd == "place":
        write(path, place(lines, sys.argv[3], int(sys.argv[4]), sys.argv[5]))
    elif cmd == "normalize":
        write(path, normalize(lines))
    elif cmd == "renum":
        write(path, renum(lines))


if __name__ == "__main__":
    main()
