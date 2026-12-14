#!/usr/bin/env python3
"""Lee racks de efectos de Akai Force / MPC (.xfx) y muestra la cadena de
inserts y los mapeos de perillas Q-Link (macros) que trae cada rack.

Soporta los dos formatos que usa Akai:
  * XML antiguo (MPC-V, <InsertEffectStrip>)
  * contenedor nuevo "ACVS": varios miembros gzip seguidos; el último es JSON
    con data.inserts.effects[] y data.qlinkFXRackMode[] (las 8 perillas).

Uso:  python3 leer_xfx.py CARPETA_O_ARCHIVO [--macros]

Decodificación de los objetivos de cada perilla (deducida de los racks de fábrica):
  parameter >= 0x6000 -> slot = (parameter >> 12) - 5  (1..4 = insert 1..4),
                         índice de parámetro = parameter & 0xFFF
  parameter 326..329  -> encendido/apagado (bypass) del insert 1..4
  behaviour 0 = continuo (Toggle: Off), 1 = Toggle, 2 = Trigger Max  (manual v3.7 p. 285)
  momentary 0 = queda donde lo dejas, 1/2 = Momentary (Go to Minimum / Go to Previous)
  controlInputRange = campo Control Input; rango invertido = botón Flip
"""
import glob, json, os, sys, zlib
import xml.etree.ElementTree as ET


def _gzip_members(data):
    out = []
    while data:
        z = zlib.decompressobj(31)
        out.append(z.decompress(data))
        data = z.unused_data
    return out


def load(path):
    raw = open(path, "rb").read()
    if raw[:2] == b"\x1f\x8b":
        js = [p for p in _gzip_members(raw) if p.strip().startswith(b"{")]
        d = json.loads(js[0])["data"]
        chain = []
        for e in d["inserts"]["effects"]:
            name = ((e.get("plugin") or {}).get("description") or {}).get("value0")
            if name:
                chain.append((name, bool(e.get("enable"))))
        return chain, d.get("qlinkFXRackMode", [])
    root = ET.fromstring(raw[raw.find(b"<?xml"):])
    strip = root.find("InsertEffectStrip")
    chain = []
    for i in range(1, 5):
        ins = strip.find("Insert%d" % i)
        if ins is not None and ins.find("Name") is not None:
            chain.append((ins.findtext("Name"), strip.findtext("InsertEnable%d" % i) == "True"))
    return chain, []


def target(t, chain):
    p = t.get("parameter", 0)
    r = t.get("parameterRange", {})
    rng = "%.2f→%.2f" % (r.get("min", 0), r.get("max", 1))
    beh = {0: "", 1: " Toggle", 2: " Trigger Max"}.get(t.get("behaviour", 0), "")
    ci = t.get("controlInputRange", {})
    if (round(ci.get("min", 0), 2), round(ci.get("max", 1), 2)) != (0, 1):
        beh += "  [solo con la perilla entre %.2f y %.2f]" % (ci.get("min", 0), ci.get("max", 1))
    if 326 <= p <= 329:
        k = p - 326
        nm = chain[k][0] if k < len(chain) else "?"
        return "ON/OFF insert%d (%s)%s" % (k + 1, nm, beh)
    if p >= 0x6000 and p < 2**31 - 1:
        k = (p >> 12) - 6
        nm = chain[k][0] if 0 <= k < len(chain) else "?"
        return "%s · p%d %s%s" % (nm, p & 0xFFF, rng, beh)
    return "(sin destino)"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    macros = "--macros" in sys.argv
    if not args:
        sys.exit(__doc__)
    files = []
    for a in args:
        files += sorted(glob.glob(os.path.join(a, "**", "*.xfx"), recursive=True)) if os.path.isdir(a) else [a]
    for f in files:
        try:
            chain, ql = load(f)
        except Exception as e:  # archivo dañado o formato desconocido
            print("%s: no se pudo leer (%s)" % (f, e))
            continue
        name = os.path.splitext(os.path.relpath(f, args[0] if os.path.isdir(args[0]) else os.path.dirname(f)))[0]
        print("%-44s %s" % (name, " → ".join(n + ("" if on else " (off)") for n, on in chain)))
        if macros:
            for i, q in enumerate(ql):
                ts = [t for t in q.get("targetData", []) if t.get("parameter", 2**31 - 1) < 2**31 - 1]
                if not ts:
                    continue
                mom = " [momentáneo]" if q.get("momentary") else ""
                print("    Q%d %-28s%s" % (i + 1, "'%s'" % q.get("name", ""), mom))
                for t in ts:
                    print("        - " + target(t, chain))


if __name__ == "__main__":
    main()
