import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from dwarf_planets.core import (analyze, chart_svg, demo_worlds, filter_worlds,
                                sort_worlds, volume_ratio_earth)
from dwarf_planets.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestAtlas(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_worlds())
        self.assertEqual(s["count"], 10)
        self.assertEqual(s["largest"], "Pluto")
        self.assertEqual(s["largest_diameter_km"], 2377)
        self.assertEqual(s["mean_diameter_km"], 1370.4)
        self.assertEqual(s["total_moons"], 13)
        self.assertEqual(s["farthest"], "Sedna")
        self.assertEqual(s["worlds"][0]["name"], "Pluto")
        self.assertEqual(s["worlds"][-1]["name"], "Salacia")

    def test_regions_and_shelves(self):
        s = analyze(demo_worlds())
        self.assertEqual(s["by_region"], {"asteroid_belt": 1, "detached": 1,
                                           "kuiper": 4, "plutino": 2, "scattered": 2})
        self.assertEqual(s["shelves"]["plutino"], ["Pluto", "Orcus"])
        self.assertEqual(s["shelves"]["asteroid_belt"], ["Ceres"])

    def test_filter_region_and_diameter(self):
        kuiper = filter_worlds(demo_worlds(), region="kuiper", min_diameter_km=1000)
        self.assertEqual([w["name"] for w in kuiper], ["Haumea", "Makemake", "Quaoar"])
        big = analyze(demo_worlds(), min_diameter_km=2000)
        self.assertEqual([w["name"] for w in big["worlds"]], ["Pluto", "Eris"])

    def test_sorting(self):
        self.assertEqual(sort_worlds(demo_worlds(), "distance")[0]["name"], "Sedna")
        self.assertEqual(sort_worlds(demo_worlds(), "period")[0]["name"], "Sedna")
        self.assertEqual(sort_worlds(demo_worlds(), "discovery")[0]["name"], "Ceres")
        self.assertEqual(sort_worlds(demo_worlds(), "name")[0]["name"], "Ceres")
        with self.assertRaises(ValueError):
            sort_worlds(demo_worlds(), "mass")

    def test_volume_ratio(self):
        self.assertEqual(volume_ratio_earth(12742), 1.0)
        self.assertAlmostEqual(volume_ratio_earth(6371), 0.125, places=6)
        pluto = [w for w in analyze(demo_worlds())["worlds"] if w["name"] == "Pluto"][0]
        self.assertAlmostEqual(pluto["volume_earth"], 0.00649, places=5)
        self.assertEqual(pluto["diameter_earth_pct"], 18.65)
        with self.assertRaises(ValueError):
            volume_ratio_earth(0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):
            analyze([dict(demo_worlds()[0], region="oort")])
        with self.assertRaises(ValueError):
            analyze([dict(demo_worlds()[0], diameter_km=-1)])
        with self.assertRaises(ValueError):
            analyze(demo_worlds(), region="kuiper", min_diameter_km=99999)
        with self.assertRaises(ValueError):
            filter_worlds(demo_worlds(), region="oort")

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_worlds()), chart_svg(demo_worlds()))
        svg = chart_svg(demo_worlds())
        for name in ["Pluto", "Eris", "Sedna", "Ceres"]:
            self.assertIn(name, svg)
        self.assertIn("#c4b5fd", svg)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1454-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "#c4b5fd"]:
            self.assertIn(needle, PAGE)
        keys = ["title", "subtitle", "worlds", "largest", "mean", "moons", "shelf",
                "minlabel", "hint", "diameter", "distance", "period", "discovery",
                "regionlabel", "volume", "years", "try", "tryhint", "analyze", "limits",
                "asteroid_belt", "plutino", "kuiper", "scattered", "detached",
                "ok", "err", "empty"]
        # equivalent key sets per language block (count inside I18N only,
        # since region names also appear in the COLORS map / example JSON)
        blocks = [part.split("\n", 1)[0] for part in
                  re.split(r'\n(?:en|pt|es):\{', PAGE)[1:]]
        self.assertEqual(len(blocks), 3)
        for key in keys:
            for block in blocks:
                self.assertEqual(
                    len(re.findall(r'(?<![A-Za-z_])' + key + r':"', block)), 1, key)
        sets = [set(re.findall(r'(?<![A-Za-z_])([a-z_]+):"', b)) for b in blocks]
        self.assertEqual(sets[0], sets[1])
        self.assertEqual(sets[1], sets[2])

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "14540"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/mundos.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(analyze(data["worlds"])["count"], 10)
        self.assertEqual(data["worlds"], demo_worlds())


if __name__ == "__main__":
    unittest.main()
