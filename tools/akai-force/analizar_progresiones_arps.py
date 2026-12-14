#!/usr/bin/env python3
"""Resume progresiones (.progression, JSON) y patrones de arpegio (.mid) de
Akai Force/MPC: acordes por progresión, largo en compases, intervalos y
rango de velocidad de cada arpegio.  Requiere `pip install mido`.

Uso: python3 analizar_progresiones_arps.py CARPETA_PROGRESIONES CARPETA_ARPS
"""
import glob, json, os, sys
import mido

prog_dir, arp_dir = sys.argv[1], sys.argv[2]
print("== PROGRESIONES")
for f in sorted(glob.glob(os.path.join(prog_dir, "*.progression"))):
    j = json.load(open(f)); p = j.get("progression", j); ch = p.get("chords", [])
    if ch:
        print(f"{p.get('name','?'):<20} tónica={p.get('rootNote','?'):<3} escala={p.get('scale','?'):<16} n={len(ch):>2}  "
              + " ".join(c.get("name", "") for c in ch))
print("== ARPEGIOS")
for f in sorted(glob.glob(os.path.join(arp_dir, "*.mid"))):
    m = mido.MidiFile(f); notes = []
    for tr in m.tracks:
        t = 0
        for msg in tr:
            t += msg.time
            if msg.type == "note_on" and msg.velocity > 0:
                notes.append((t, msg.note, msg.velocity))
    if not notes:
        continue
    beats = max(n[0] for n in notes) / m.ticks_per_beat + 0.25
    ps = sorted({n[1] for n in notes}); vel = [n[2] for n in notes]
    print(f"{os.path.basename(f)[:-4]:<36} notas={len(notes):>3} compases={-(-beats // 4):.0f} "
          f"intervalos={[p - ps[0] for p in ps]} vel={min(vel)}-{max(vel)}")
