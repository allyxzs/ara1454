"""Core of ARA 1454 Dwarf Planets Atlas: small worlds, shelves by region, stats.

Data are real, rounded/approximate published values for ten well-known dwarf
planets and large trans-Neptunian objects (diameter km, semi-major axis AU,
orbital period years, known moons, discovery year, dynamical region).
"""
from collections import Counter

EARTH_DIAMETER_KM = 12742.0
REGIONS = {"asteroid_belt", "plutino", "kuiper", "scattered", "detached"}
SORTS = {"diameter", "distance", "period", "discovery", "name"}


def volume_ratio_earth(diameter_km):
    """Volume relative to Earth, assuming spheres: (d / d_earth) ** 3."""
    d = float(diameter_km)
    if d <= 0:
        raise ValueError("diameter must be positive")
    return round((d / EARTH_DIAMETER_KM) ** 3, 6)


def validate(worlds):
    if not worlds:
        raise ValueError("no worlds")
    seen = set()
    for w in worlds:
        name = w.get("name")
        if not name:
            raise ValueError("world without name")
        if name in seen:
            raise ValueError(f"duplicate world: {name}")
        seen.add(name)
        if w.get("region") not in REGIONS:
            raise ValueError(f"unknown region: {w.get('region')}")
        if float(w["diameter_km"]) <= 0:
            raise ValueError(f"bad diameter: {name}")
        if float(w["semi_major_au"]) <= 0:
            raise ValueError(f"bad semi-major axis: {name}")
        if float(w["period_years"]) <= 0:
            raise ValueError(f"bad period: {name}")
        if int(w["moons"]) < 0:
            raise ValueError(f"bad moon count: {name}")
        if not (1500 <= int(w["discovery_year"]) <= 2100):
            raise ValueError(f"bad discovery year: {name}")


def enrich(world):
    w = dict(world)
    w["volume_earth"] = volume_ratio_earth(w["diameter_km"])
    w["diameter_earth_pct"] = round(float(w["diameter_km"]) / EARTH_DIAMETER_KM * 100, 2)
    return w


def sort_worlds(worlds, sort="diameter"):
    if sort not in SORTS:
        raise ValueError(f"unknown sort: {sort}")
    if sort == "name":
        return sorted(worlds, key=lambda w: w["name"])
    if sort == "discovery":
        return sorted(worlds, key=lambda w: (int(w["discovery_year"]), w["name"]))
    key = {"diameter": "diameter_km", "distance": "semi_major_au",
           "period": "period_years"}[sort]
    return sorted(worlds, key=lambda w: (-float(w[key]), w["name"]))


def filter_worlds(worlds, region=None, min_diameter_km=0):
    validate(worlds)
    if region is not None and region not in REGIONS:
        raise ValueError(f"unknown region: {region}")
    floor = float(min_diameter_km)
    if floor < 0:
        raise ValueError("negative minimum diameter")
    return [enrich(w) for w in sort_worlds(worlds)
            if (region is None or w["region"] == region)
            and float(w["diameter_km"]) >= floor]


def analyze(worlds, region=None, min_diameter_km=0, sort="diameter"):
    validate(worlds)
    selected = [enrich(w) for w in sort_worlds(
        [w for w in worlds
         if (region is None or w["region"] == region)
         and float(w["diameter_km"]) >= float(min_diameter_km)], sort)]
    if region is not None and region not in REGIONS:
        raise ValueError(f"unknown region: {region}")
    if not selected:
        raise ValueError("no worlds match the filter")
    diameters = [float(w["diameter_km"]) for w in selected]
    largest = max(selected, key=lambda w: float(w["diameter_km"]))
    farthest = max(selected, key=lambda w: float(w["semi_major_au"]))
    by_region = dict(sorted(Counter(w["region"] for w in selected).items()))
    shelves = {}
    for w in sort_worlds(selected):
        shelves.setdefault(w["region"], []).append(w["name"])
    return {
        "agent": "ara1454", "date": "2026-12-18", "count": len(selected),
        "total_worlds": len(worlds),
        "largest": largest["name"], "largest_diameter_km": float(largest["diameter_km"]),
        "farthest": farthest["name"], "farthest_au": float(farthest["semi_major_au"]),
        "mean_diameter_km": round(sum(diameters) / len(diameters), 1),
        "median_diameter_km": round(sorted(diameters)[len(diameters) // 2]
                                     if len(diameters) % 2
                                     else (sorted(diameters)[len(diameters) // 2 - 1]
                                           + sorted(diameters)[len(diameters) // 2]) / 2, 1),
        "total_moons": sum(int(w["moons"]) for w in selected),
        "by_region": by_region, "shelves": shelves,
        "worlds": selected,
    }


def demo_worlds():
    return [
        {"name": "Ceres", "diameter_km": 940, "semi_major_au": 2.77, "period_years": 4.6,
         "moons": 0, "discovery_year": 1801, "region": "asteroid_belt"},
        {"name": "Pluto", "diameter_km": 2377, "semi_major_au": 39.48, "period_years": 247.9,
         "moons": 5, "discovery_year": 1930, "region": "plutino"},
        {"name": "Orcus", "diameter_km": 910, "semi_major_au": 39.4, "period_years": 245,
         "moons": 1, "discovery_year": 2004, "region": "plutino"},
        {"name": "Salacia", "diameter_km": 846, "semi_major_au": 42.2, "period_years": 274,
         "moons": 1, "discovery_year": 2004, "region": "kuiper"},
        {"name": "Haumea", "diameter_km": 1560, "semi_major_au": 43.2, "period_years": 284,
         "moons": 2, "discovery_year": 2004, "region": "kuiper"},
        {"name": "Quaoar", "diameter_km": 1090, "semi_major_au": 43.7, "period_years": 288,
         "moons": 1, "discovery_year": 2002, "region": "kuiper"},
        {"name": "Makemake", "diameter_km": 1430, "semi_major_au": 45.4, "period_years": 305,
         "moons": 1, "discovery_year": 2005, "region": "kuiper"},
        {"name": "Gonggong", "diameter_km": 1230, "semi_major_au": 67.4, "period_years": 554,
         "moons": 1, "discovery_year": 2007, "region": "scattered"},
        {"name": "Eris", "diameter_km": 2326, "semi_major_au": 67.8, "period_years": 558,
         "moons": 1, "discovery_year": 2005, "region": "scattered"},
        {"name": "Sedna", "diameter_km": 995, "semi_major_au": 506, "period_years": 11400,
         "moons": 0, "discovery_year": 2003, "region": "detached"},
    ]


def chart_svg(worlds):
    s = analyze(worlds)
    ordered = sort_worlds(s["worlds"])
    max_d = max(float(w["diameter_km"]) for w in ordered) or 1
    colors = {"asteroid_belt": "#fbbf24", "plutino": "#c4b5fd", "kuiper": "#818cf8",
              "scattered": "#f472b6", "detached": "#38bdf8"}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 520" role="img" aria-label="Dwarf planet diameters">',
           '<rect width="880" height="520" fill="#120a24"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#f3efff">ARA 1454 — Small worlds by diameter (km)</text>']
    for i, w in enumerate(ordered):
        y = 78 + i * 42
        width = float(w["diameter_km"]) / max_d * 560
        out.append(f'<text x="40" y="{y + 20}" font-family="monospace" font-size="15" fill="#e9e2ff">{w["name"]}</text>')
        out.append(f'<rect x="170" y="{y}" width="{width:.1f}" height="26" rx="13" fill="{colors[w["region"]]}"/>')
        out.append(f'<text x="{182 + width:.1f}" y="{y + 20}" font-family="monospace" font-size="14" fill="#c4b5fd">{float(w["diameter_km"]):.0f} km · {float(w["semi_major_au"]):g} AU</text>')
    out.append('<text x="40" y="505" font-family="monospace" font-size="13" fill="#a99fd0">Approximate published values · color = dynamical region</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
