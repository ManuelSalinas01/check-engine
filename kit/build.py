"""Checks the entries and builds the galaxy: one HTML file with the page and all its data inside.

Run     python kit/build.py               build everything
        python kit/build.py engine.json   only check that one file of entries
Reads   car.json, entries/*.json and, if it is there, notes/nhtsa-bulletins.tsv
Writes  "<short name> Check Engine.html"  the finished galaxy
        kit/app/page.html                   the same page, for the desktop app
        review.txt                          every entry with its write-up, and every link as a sentence, to proofread;
                                            for one file only: review-engine.txt, and nothing else
Nothing is built until every listed problem is fixed.
"""
import html, json, os, re, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

KIT = Path(__file__).resolve().parent
TYPES = ("symptom", "cause", "code", "fix", "part", "topic")
TROUBLE = ("symptom", "cause", "code")
# How a link is written on an entry -> (kind, True when the entry named in it is the one doing the causing or fixing)
LINKS = {"caused_by": ("causes", True), "leads_to": ("causes", False), "fixed_by": ("fixes", True),
         "fixes": ("fixes", False), "parts": ("part", False), "related": ("related", False)}
KINDS = {"causes": "causes", "fixes": "fixes", "part": "involves", "related": "is related to"}  # strongest first
TEXTS, LISTS = ("label", "type", "system", "also", "summary", "same_as"), ("how", "sources", *LINKS)
ID = r"[a-z0-9]+(-[a-z0-9]+)*"
JUNK = re.compile(r"https?://|\\n|<\w+>|\*\*|\]\(|[(\[](?:snippet|search result|unverified|unsourced)|research notes", re.I)
CODE = re.compile(r"\b[PBCU][0-3][0-9A-F]{3}(?=(?:[0-9A-F]{2})?\b)")  # P030027 is P0300 with two digits of detail
VIN = re.compile(r"\b(?=\w*\d)(?=\w*[A-Z])[A-HJ-NPR-Z0-9]{17}\b")


def width(text):  # Chinese, Japanese and Korean signs take the room of two letters
    return sum(1 + (unicodedata.east_asian_width(c) in "WF") for c in text)


def fault_codes(text):  # "P0301-P0306" names all six
    every = lambda m: " ".join(f"{m[1]}{n:02X}" for n in range(int(m[2], 16), int(m[3], 16) + 1))
    return set(CODE.findall(re.sub(r"\b([PBCU][0-3][0-9A-F])([0-9A-F]{2}) ?(?:[-–]|TO|THRU|THROUGH) ?\1([0-9A-F]{2})\b", every, text.upper())))


def plain(text):  # so that T-SB-0010-24 and TSB001024 are the same
    return re.sub(r"[\W_]", "", text.upper())


def fits(field, value):
    if field in LISTS:
        return isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value)
    return field in TEXTS and isinstance(value, str)


def car_ok(car):
    systems = car.get("systems")
    return (set(car) - {"common"} == {"name", "short", "make", "systems"} and isinstance(systems, dict) and fits("how", car.get("common", []))
            and all(isinstance(car[k], str) and re.search(r"\w", car[k]) for k in ("name", "short", "make"))
            and all(re.fullmatch(ID, k) and isinstance(v, str) and v.strip() for k, v in systems.items()))


def build(car, files, bulletins=()):
    """files: {file name: {entry id: entry}}; bulletins: (NHTSA's number, the maker's number, fault codes named in it). Returns the graph, the problems, softer hints, and the files each link is written in."""
    bad, hints, entries, home, written = [], [], {}, {}, defaultdict(set)
    wrong = lambda i, why: bad.append(f"{home[i]} | {i}: {why}")
    for name, group in files.items():
        for i, e in group.items():
            if i in entries:
                wrong(i, f"also written in {name}; keep one, or rename one and give it same_as")
            entries[i], home[i] = {}, name
            for field, value in (e.items() if isinstance(e, dict) else [("the whole entry", e)]):
                value = [value] if field in LISTS and isinstance(value, str) else value
                if fits(field, value):
                    entries[i][field] = value
                else:
                    wrong(i, f"{field} is not a known field, or its value is not {'a list of texts' if field in LISTS else 'a text'}")
    same = {i: e["same_as"] for i, e in entries.items() if e.get("same_as")}
    for i, keep in same.items():
        if keep not in entries or keep in same:
            wrong(i, f"same_as must name an entry that stays, not '{keep}'")
    nodes = {i: {"id": i, **{k: e.get(k, "").strip() for k in TEXTS if k != "same_as"}, "how": e.get("how", []),
                 "sources": list(e.get("sources", []))} for i, e in entries.items() if i not in same}
    for i, keep in same.items():
        if keep in nodes:  # the duplicate's name stays searchable and its sources stay listed
            nodes[keep]["also"] += f" {entries[i].get('label', '')} {entries[i].get('also', '')}"
            nodes[keep]["sources"] += [u for u in entries[i].get("sources", []) if u not in nodes[keep]["sources"]]

    best = {}  # two entries share one link: the strongest
    for i, e in entries.items():
        for field, (kind, flip) in LINKS.items():
            for other in e.get(field, []):
                a, b = same.get(i, i), same.get(other, other)
                if a not in nodes or b not in nodes:
                    wrong(i, f"{field} names '{other}', which is not an entry")
                    continue
                s, t = (b, a) if flip else (a, b)
                types, k, pair = (nodes[s]["type"], nodes[t]["type"]), kind, frozenset((s, t))
                if "topic" in types and k in ("causes", "fixes"):
                    k = "related"  # background neither causes nor fixes anything
                if (k == "causes" and types[1] not in TROUBLE) or (k == "fixes" and (types[0] not in ("fix", "part") or types[1] == "fix")):
                    wrong(i, f"a {types[0]} cannot be what {k} a {types[1]} ({s} -> {t})")
                old = best.get(pair)
                if old and old["k"] == k != "related" and old["s"] != s:
                    wrong(i, f"{s} and {t}: each {KINDS[k]} the other; keep the direction that is true")
                if s != t and (not old or list(KINDS).index(k) < list(KINDS).index(old["k"])):
                    best[pair] = {"s": s, "t": t, "k": k}
                written[pair].add(home[i])

    linked = {x for e in best.values() for x in (e["s"], e["t"])}
    explained = {e["t"] for e in best.values() if e["k"] in ("causes", "fixes")}
    labels, size = Counter(n["label"].lower() for n in nodes.values()), Counter(n["system"] for n in nodes.values())
    for i, n in nodes.items():
        words = sum(any(map(str.isalnum, w)) for w in n["summary"].split())  # the dash of a list line is no word
        text = " ".join([n["label"], n["summary"], *n["how"]])
        for problem, why in (
            (not re.fullmatch(ID, i), "the id must be lower-case-words-with-dashes"),
            (n["type"] not in TYPES, f"unknown type '{n['type']}'"),
            (n["system"] not in car["systems"], f"system '{n['system']}' is not in car.json"),
            (not 1 <= width(n["label"]) <= 26, f"the label must be 1 to 26 characters, not {width(n['label'])}; a Chinese, Japanese or Korean sign counts as two"),
            (labels[n["label"].lower()] > 1, f"the label '{n['label']}' is used more than once"),
            (len(n["summary"]) < 25 or words > 130, f"the write-up must be 5 to 130 words, not {words}"),
            (JUNK.search(text), "the text still has an address, markup or a research remark in it"),
            (VIN.search(" ".join([text, n["also"], *n["sources"]])), "it holds a full VIN; cut its last six characters, and leave out an address that has it"),
            (n["type"] in TROUBLE and not 3 <= len(n["how"]) <= 6, f"needs 3 to 6 repair steps, not {len(n['how'])}"),
            (not all(re.fullmatch(r"https?://([\w-]+\.)+\w+(:\d+)?([/?#]\S*)?", u) for u in n["sources"]), "a source is not a web address"),
            (i not in linked, "linked to nothing"),
        ):
            if problem:
                wrong(i, why)
        if n["type"] == "symptom" and i not in explained:
            hints.append(f"{home[i]} | {i}: a symptom with no cause and no fix linked to it; fine if there really is none")
        codes, whole = fault_codes(f"{n['label']} {n['also']}"), plain(json.dumps(n, ensure_ascii=False))
        missed = [number or key for key, number, named in bulletins if codes & named and key not in whole
                  and (plain(re.sub(r"(?i)^\D+|\W*rev.*", "", number)) or key) not in whole]
        if missed:
            hints.append(f"{home[i]} | {i}: does not mention these bulletins, which name its codes: {', '.join(dict.fromkeys(missed))}")
    bad += [f"car.json | common names '{i}', which is not a symptom" for i in car.get("common", []) if nodes.get(i, {}).get("type") != "symptom"]
    bad += [f"car.json | system '{s}' has {size[s]} entries; move them to a neighbour and take it out of car.json" for s in car["systems"] if size[s] < 4]
    hints.append(f"{sum(not n['sources'] for n in nodes.values())} of {len(nodes)} entries have no source; the page says so on each")
    # an entry without repair steps has no "how" at all, or the page would show an empty heading for it
    tidy = [{k: v for k, v in n.items() if v or k != "how"} for n in nodes.values()]
    return {"car": car, "nodes": tidy, "edges": list(best.values())}, bad, hints, written


def render(page, graph):
    data = json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    sound = (KIT / "sound.js").read_text(encoding="utf-8")
    for key, value in (("SOUND", sound), ("NAME", html.escape(graph["car"]["name"])), ("SHORT", html.escape(graph["car"]["short"])), ("DATA", data)):
        page = page.replace("{{" + key + "}}", value)
    return page


def once(pairs):
    got = dict(pairs)
    if len(got) < len(pairs):
        raise ValueError("the same name is used twice: " + str([k for k, n in Counter(k for k, _ in pairs).items() if n > 1]))
    return got


def load(path):
    try:
        got = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=once)
        if isinstance(got, dict):
            return got
        problem = "must be one object, { ... }"
    except (OSError, ValueError) as error:
        problem = error
    sys.exit(f"{path}: {problem}")


def _self_check():
    text = "Shakes at stop lights </script> when warm."
    entry = lambda type_, label, **more: {"type": type_, "label": label, "system": "engine", "summary": text,
                                          **({"how": ["a", "b", "c"]} if type_ in TROUBLE else {}), **more}
    car = {"name": "2000 Test <Car>", "short": "Car", "make": "Test", "systems": {"engine": "Engine"}}
    assert car_ok(car) and not car_ok(car | {"vin": "1"}) and not car_ok(car | {"systems": {"Big Engine": "x"}})
    files = {"a.json": {"rough-idle": entry("symptom", "Rough idle", caused_by=["misfire", "old-name"], related="coil"),
                        "misfire": entry("cause", "Misfire", fixed_by=["coil"], sources=["https://a.b/c"])},
             "b.json": {"coil": entry("part", "Coil"), "old-name": {"same_as": "misfire", "label": "Dead cylinder", "sources": ["https://d.e/f"]},
                        "oil": entry("topic", "Oil", leads_to=["misfire"])}}
    graph, bad, _, written = build(car | {"common": ["rough-idle"]}, files)
    assert not bad, bad
    assert "common names 'misfire'" in build(car | {"common": ["misfire"]}, files)[1][0]
    assert {(e["s"], e["t"], e["k"]) for e in graph["edges"]} == {
        ("misfire", "rough-idle", "causes"), ("rough-idle", "coil", "related"), ("coil", "misfire", "fixes"), ("oil", "misfire", "related")}
    assert written[frozenset(("oil", "misfire"))] == {"b.json"}
    nodes = {n["id"]: n for n in graph["nodes"]}
    assert "Dead cylinder" in nodes["misfire"]["also"] and len(nodes["misfire"]["sources"]) == 2 and "how" not in nodes["coil"]
    page = render("<title>{{NAME}}</title><script>{{DATA}}</script>", graph)
    assert page.count("</script>") == 1 and "&lt;Car&gt;" in page and "{{" not in page
    code = {"c.json": {"p0301": entry("code", "P0301-P0303 misfire", also="P0420, bulletin 0010-24", sources=["https://a.b/MC-1003.pdf"])}}
    rows = [("1001", "TSB 18-1", "p042000"), ("1002", "TSB 18-2", "P0999"), ("1003", "TSB 18-3", "P0302"),
            ("1004", "TSB001024 Rev1", "P0302"), ("1005", "", "P0302"), ("1006", "TSB 18-1", "P0420")]
    hint = build(car, code, [(key, number, fault_codes(text)) for key, number, text in rows])[2][0]
    assert hint.endswith("name its codes: TSB 18-1, 1005"), hint
    files["a.json"]["misfire"] |= {"caused_by": ["rough-idle", "ghost"], "label": "エンジン" * 4, "also": "1AAAA2AA3AA456789", "how": [], "sources": [{"url": 1}], "note": "hm"}
    files["b.json"]["coil"] = None
    found = "\n".join(build(car, files)[1])
    assert all(x in found for x in ("a.json | misfire: rough-idle and misfire: each causes the other", "'ghost'", "not 32", "full VIN",
                                    "repair steps", "sources is not", "note is not", "b.json | coil: the whole entry")), found


def main():
    _self_check()
    os.chdir(KIT.parent)
    only = Path(sys.argv[1]).name if len(sys.argv) > 1 else ""
    car = load(Path("car.json"))
    if not car_ok(car):
        sys.exit("car.json must hold exactly name, short and make (texts), systems (lower-case-words-with-dashes: a name to show) and, if you like, common (a list of symptom ids). Everything in it ends up in the page.")
    files = {}
    for p in sorted(Path("entries").glob("*.json")):
        try:
            files[p.name] = load(p)
        except SystemExit as error:
            if only in ("", p.name):
                raise
            print(f"{error}\nAnother helper may be writing that file right now. Links into it look wrong below: leave them, and check again later.")
    if only and only not in files:
        sys.exit(f"there is no entries/{only}")
    table = Path("notes", "nhtsa-bulletins.tsv")
    rows = [line.split("\t") for line in table.read_text(encoding="utf-8").splitlines()[1:]] if table.exists() else []
    graph, bad, hints, written = build(car, files, [(r[0], r[1], fault_codes(r[4])) for r in rows if len(r) > 4])
    home = {i: name for name, group in files.items() for i in group}
    label = {n["id"]: n["label"] for n in graph["nodes"]}
    lines = [f"{home[n['id']]} | {n['id']} | {n['label']} | {n['type']} | {n['system']}\n    " + " ".join(n["summary"].split()) for n in graph["nodes"]]
    links = [f"{' + '.join(sorted(written[frozenset((e['s'], e['t']))]))} | {label[e['s']]} {KINDS[e['k']]} {label[e['t']]}" for e in graph["edges"]]
    mine = lambda rows: sorted({r for r in rows if only in r.split(" | ")[0]})
    Path(f"review-{Path(only).stem}.txt" if only else "review.txt").write_text("\n".join([
        "ENTRIES: file | id | label | type | system, and the write-up below", *mine(lines), "",
        "LINKS: file the link is written in | a sentence that must be true", *mine(links), "", "HINTS", *mine(hints)]), encoding="utf-8")
    if only:
        print(*mine(hints), *(mine(bad) or ["nothing to fix in " + only]), sep="\n")
        return
    kinds = Counter(n["type"] for n in graph["nodes"])
    print(f"{len(graph['nodes'])} entries ({', '.join(f'{kinds[t]} {t}' for t in TYPES)}), {len(graph['edges'])} links, {len(car['systems'])} systems")
    print("Hints:", *hints, sep="\n")
    if bad:
        sys.exit("\nNot built. Fix these first:\n" + "\n".join(sorted(set(bad))))
    page = render((KIT / "page.html").read_text(encoding="utf-8"), graph)
    out = Path("Check Engine.html")
    for path in (out, KIT / "app" / "page.html"):
        path.write_text(page, encoding="utf-8", newline="\n")
    print(f"Built {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
