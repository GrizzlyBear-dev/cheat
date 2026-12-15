#!/usr/bin/env python3
"""Nummern in cheat.md verwalten (Zehnerschritte wie bei BASIC). Wird von `cheat` aufgerufen.

Jedes Blatt hat eigene Nummern ab 010.

  nummern.py next FILE BLATT            nächster freier Zehner am Ende des Blatts
  nummern.py place FILE BLATT NR TEXT   Eintrag nach Nummer einsortieren
  nummern.py normalize FILE             Zeilen ohne Nummer bekommen eine, Leerzeilen aufräumen (alle Blätter)
  nummern.py renum FILE BLATT           ein Blatt neu durchnummerieren
"""
import pathlib
import re
import sys

STEP, MAX = 10, 999
ENTRY = re.compile(r"^(\d{3})(?:\s+(.*))?$")   # auch "120" ohne Text (Platzhalter)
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
        die("keine Nummer mehr frei → cheat N renum")
    return n


def blocks(lines):
    """Zerlegt in Blätter: [(nummer oder None, [überschrift], [einträge])]"""
    out = [(None, [], [])]
    for l in lines:
        m = HEAD.match(l)
        if m:
            out.append((m[1], [l], []))
        else:
            out[-1][2].append(l)
    return out


def join(parts):
    return [l for _, head, body in parts for l in head + body]


def normalize(body):
    """Einträge EINES Blatts: Zeilen ohne Nummer bekommen eine aus der Lücke."""
    used = {num(l) for l in body} - {None}
    out, i = [], 0
    while i < len(body):
        if num(body[i]) is not None:
            out.append(body[i])
            i += 1
            continue
        j = i   # Block aufeinanderfolgender Zeilen ohne Nummer: i bis j
        while j < len(body) and num(body[j]) is None:
            j += 1
        block = body[i:j]
        hi = num(body[j]) if j < len(body) else None
        lo = num(out[-1]) if out else 0
        ids = []
        if hi is not None:
            free = [n for n in range(lo + 1, hi) if n not in used]
            if len(free) >= len(block):
                ids = [free[(k + 1) * len(free) // (len(block) + 1)] for k in range(len(block))]
            else:
                print(f"⚠ keine Lücke vor {hi:03d} frei, Nummer kommt vom Ende → cheat N renum", file=sys.stderr)
        for k, text in enumerate(block):
            n = ids[k] if ids else next_num(used)
            used.add(n)
            out.append(f"{n:03d} {text}")
        i = j
    return out


def place(body, n, text):
    if not 1 <= n <= MAX:
        die(f"Nummer muss zwischen 1 und {MAX} liegen")
    for l in body:
        if num(l) == n:
            die(f"{n:03d} ist auf diesem Blatt schon belegt: {l}")
    pos = next((i for i, l in enumerate(body) if (num(l) or 0) > n), len(body))
    return body[:pos] + [f"{n:03d} {text}"] + body[pos:]


def renum(body):
    body = normalize(body)
    step = next((s for s in (10, 5, 2, 1) if len(body) * s <= MAX), None) or die("zu viele Einträge")
    return [f"{(i + 1) * step:03d} {ENTRY.match(l)[2] or ''}".rstrip() for i, l in enumerate(body)]


def main():
    cmd, path = sys.argv[1], pathlib.Path(sys.argv[2])
    parts = blocks(read(path))
    if cmd == "normalize":
        # vor der ersten Überschrift steht normalerweise nichts, sonst bleibt es unverändert
        write(path, join([(n, h, normalize(b) if h else b) for n, h, b in parts]))
        return
    sheet = sys.argv[3]
    body = next((b for n, _, b in parts if n == sheet), None)
    if body is None:
        die(f"Blatt {sheet} gibt es nicht")
    if cmd == "next":
        print(f"{next_num({num(l) for l in body} - {None}):03d}")
        return
    new = place(body, int(sys.argv[4]), sys.argv[5]) if cmd == "place" else renum(body)
    write(path, join([(n, h, new if b is body else b) for n, h, b in parts]))


if __name__ == "__main__":
    main()
