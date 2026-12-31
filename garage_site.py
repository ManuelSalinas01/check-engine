"""Builds the website: the Garage and one galaxy per car.

Run     python garage_site.py                    writes _site/, ready for GitHub Pages or any web server
Reads   cars/<name>/car.json and entries/*.json, kit/page.html, garage.html
A car that breaks a rule stops the build, so a bad research run never replaces a working site.
"""
import html, json, os, re, shutil, sys
from datetime import datetime, timezone
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import build as kit  # noqa: E402


def read_car(folder):
    car = kit.load(folder / "car.json")
    if not re.fullmatch(kit.ID, folder.name) or not kit.car_ok(car):
        sys.exit(f"{folder}: the folder name or car.json breaks the rules")
    files = {p.name: kit.load(p) for p in sorted((folder / "entries").glob("*.json"))}
    graph, bad, _, _ = kit.build(car, files)
    if bad or not graph["nodes"]:
        sys.exit(f"{folder} was not built:\n" + "\n".join(sorted(set(bad)) or ["no entries"]))
    return graph


def main():
    out, repo = ROOT / "_site", os.environ.get("GITHUB_REPOSITORY", "")
    if repo and not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        sys.exit("GITHUB_REPOSITORY must look like owner/name")
    page, cars = (ROOT / "kit" / "page.html").read_text(encoding="utf-8"), []
    graphs = {f.name: read_car(f) for f in sorted(ROOT.glob("cars/*")) if f.is_dir()}
    menu = html.escape(json.dumps([[name, g["car"]["name"]] for name, g in graphs.items()], ensure_ascii=False))
    shutil.rmtree(out, ignore_errors=True)  # only after every car passed
    for name, graph in graphs.items():
        (out / name).mkdir(parents=True)
        (out / name / "index.html").write_text(kit.render(page.replace('<html lang="en">', f'<html lang="en" data-car="{name}" data-cars="{menu}">', 1), graph), encoding="utf-8", newline="\n")
        cars.append({"id": name, "name": graph["car"]["name"], "entries": len(graph["nodes"]),
                     "systems": len(graph["car"]["systems"]), "kinds": Counter(n["type"] for n in graph["nodes"])})
    built = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    data = json.dumps({"repo": repo, "built": built, "cars": cars}, ensure_ascii=False).replace("<", "\\u003c")
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text((ROOT / "garage.html").read_text(encoding="utf-8").replace("{{SOUND}}", (ROOT / "kit" / "sound.js").read_text(encoding="utf-8")).replace("{{DATA}}", data), encoding="utf-8", newline="\n")
    print(f"Built {out.name}: {', '.join(c['name'] + ' (' + str(c['entries']) + ')' for c in cars) or 'an empty garage'}")


if __name__ == "__main__":
    main()
