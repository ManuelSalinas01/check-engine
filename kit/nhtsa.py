"""Saves what NHTSA, the US road safety agency, holds on a car: every owner complaint, recall, investigation and
service bulletin, one per line, as tables in the notes/ of this project.
  python kit/nhtsa.py 2018 ford                              lists the model names NHTSA uses
  python kit/nhtsa.py 2018 ford "F-150" "F-150 SUPER CREW"   saves what is filed under these names
"""
import json, re, sys, time
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import urlopen

TABLES = {  # file: (list in the answer, its fields; the first one is the record's number)
    "complaints": ("complaints", "nhtsaIdNumber dateOfIncident vin components crash fire numberOfInjuries description"),
    "recalls": ("recalls", "nhtsaCampaignNumber reportReceivedDate components summary consequence correctiveAction"),
    "investigations": ("investigations", "nhtsaActionNumber dateOpened components subject summary"),
    "bulletins": ("manufacturerCommunications", "nhtsaIdNumber manufacturerCommunicationNumber communicationDate components summary"),
}
RECALL_LIST = "NHTSACampaignNumber ReportReceivedDate Component Summary Consequence Remedy"  # the recall fields under other names


def get(path):
    for pause in (5, 30, 0):  # the server drops a request now and then
        try:
            with urlopen("https://api.nhtsa.gov/" + path, timeout=120) as answer:
                return json.loads(answer.read().decode("utf-8"))
        except HTTPError as error:
            if error.code in (400, 404):  # its way of saying that it has nothing
                return {}
            if not pause:
                raise
        time.sleep(pause)


def row(record, fields):
    cells = []
    for field in fields.split():
        v = record.get(field)
        v = ", ".join(x["name"] for x in v) if isinstance(v, list) else "" if v is None else str(v)
        v = re.sub(r"</?[a-zA-Z][^<>]*>|\s+", " ", v).strip()
        v = re.sub(r"^(\d{4}-\d\d-\d\d)T.*", r"\1", v)
        cells.append(re.sub(r"^(\d\d)/(\d\d)/(\d{4})$", r"\3-\2-\1", v))  # the recall list writes day/month/year
    return cells


def main(year, make, *names):
    make = quote(make, safe="")
    known = {x["model"] for x in get(f"products/vehicle/models?modelYear={year}&make={make}&issueType=c&max=500").get("results", [])}
    known |= {x["Model"] for x in get(f"SafetyRatings/modelyear/{year}/make/{make}").get("Results", [])}
    if not names:
        return print("\n".join(sorted(known)) or "NHTSA has no cars of this make and year")
    if unknown := {x.upper() for x in names} - {x.upper() for x in known}:
        sys.exit(f"Nothing saved. Copy the names exactly as the list has them, double spaces too. Not in it: {', '.join(sorted(unknown))}")
    saved = {table: {} for table in TABLES}
    for name in names:
        car, before, n = f"make={make}&model={quote(name, safe='')}&modelYear={year}", len(saved["complaints"]), 0
        for x in get("recalls/recallsByVehicle?" + car).get("results", []):  # has recalls that the big list below lacks
            saved["recalls"].setdefault(x["NHTSACampaignNumber"], row(x, RECALL_LIST))
        # one version of the car per request: asked for all at once, the server gives up on big sellers
        while version := get(f"vehicles/byYmmt?{car}&productDetail=all&max=1&offset={n}").get("results"):
            n += 1
            for table, (key, fields) in TABLES.items():
                for x in (version[0].get("safetyIssues") or {}).get(key) or []:
                    cells = row(x, fields)
                    # up to about 2002 one complaint number can hold several faults
                    saved[table].setdefault(tuple(cells) if table == "complaints" else cells[0], cells)
        print(f"{name}: {len(saved['complaints']) - before} new complaints  https://api.nhtsa.gov/complaints/complaintsByVehicle?{car}")
    notes = Path(__file__).resolve().parent.parent / "notes"
    notes.mkdir(exist_ok=True)
    for table, (_, fields) in TABLES.items():
        lines = [fields.split(), *saved[table].values()]
        (notes / f"nhtsa-{table}.tsv").write_text("".join("\t".join(x) + "\n" for x in lines), encoding="utf-8", newline="\n")
        print(len(saved[table]), table)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
