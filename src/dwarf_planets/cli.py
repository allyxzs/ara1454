import argparse, json, sys
from .core import analyze, chart_svg, demo_worlds
from .server import serve

TITLES = {"en": "ARA 1454 — Dwarf Planets Atlas (demo, 2026-12-18)",
          "pt": "ARA 1454 — Atlas de Planetas Anões (demo, 2026-12-18)",
          "es": "ARA 1454 — Atlas de Planetas Enanos (demo, 2026-12-18)"}
REGION_LABEL = {
    "en": {"asteroid_belt": "asteroid belt", "plutino": "plutino", "kuiper": "Kuiper belt",
           "scattered": "scattered disc", "detached": "detached"},
    "pt": {"asteroid_belt": "cinturão de asteroides", "plutino": "plutino", "kuiper": "cinturão de Kuiper",
           "scattered": "disco disperso", "detached": "destacado"},
    "es": {"asteroid_belt": "cinturón de asteroides", "plutino": "plutino", "kuiper": "cinturón de Kuiper",
           "scattered": "disco disperso", "detached": "separado"},
}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    labels = REGION_LABEL.get(lang, REGION_LABEL["en"])
    for w in summary["worlds"]:
        print(f"- {w['name']:<10} {float(w['diameter_km']):>6.0f} km  "
              f"{float(w['semi_major_au']):>7g} AU  {float(w['period_years']):>7g} yr  "
              f"moons {int(w['moons'])}  {int(w['discovery_year'])}  {labels[w['region']]}")
    print(f"{summary['count']} worlds · largest {summary['largest']} "
          f"{summary['largest_diameter_km']:.0f} km · mean {summary['mean_diameter_km']} km · "
          f"moons {summary['total_moons']} · farthest {summary['farthest']} {summary['farthest_au']:g} AU")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1454 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1454")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "atlas", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--region", default=None)
    ap.add_argument("--min-diameter", type=float, default=0)
    ap.add_argument("--sort", default="diameter",
                    choices=["diameter", "distance", "period", "discovery", "name"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_worlds(), a.region, a.min_diameter, a.sort), a.lang); return 0
    if a.cmd == "atlas":
        if not a.arg:
            print("usage: ara1454 atlas exemplo/mundos.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["worlds"], a.region, a.min_diameter, a.sort), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_worlds()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
