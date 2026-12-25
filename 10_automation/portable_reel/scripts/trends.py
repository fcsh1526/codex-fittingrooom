"""Mira weekly research, live refresh or reproducible offline check. Standard library only."""
import argparse
import csv
import datetime as dt
import hashlib
import html
import io
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

SITE = "https://mika-lin-weekly.pplx.app/"
BUNDLE = Path(__file__).resolve().parents[1] / "assets" / "trends.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def iso(day):
    y, w, _ = day.isocalendar()
    return f"{y}-W{w:02d}"


def start_of(week):
    y, w = week.split("-W")
    return dt.date.fromisocalendar(int(y), int(w), 1)


def window(index, today):
    entries = {}
    for row in index:
        week = row["week"]
        if not re.fullmatch(r"\d{4}-W\d{2}", week) or week > iso(today):
            continue
        start_of(week)
        require(week not in entries, "Duplicate week " + week)
        entries[week] = row
    require(entries, "No published ISO week")
    monday = start_of(max(entries))
    weeks = [iso(monday - dt.timedelta(weeks=i)) for i in range(4, -1, -1)]
    for week in weeks:
        require(week in entries, "Missing week " + week)
    return [entries[w] for w in weeks]


def plain(s):
    return html.unescape(re.sub(r"<[^>]*>", "", s)).strip()


def read_week(row, raw, page):
    week = row["week"]
    title = re.search(r"<title[^>]*>(.*?)</title>", page, re.I | re.S)
    require(title and week in plain(title[1]),
            "Wrong HTML week " + week)
    table = {}
    for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>", page, re.I | re.S):
        cells = re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.I | re.S)
        if len(cells) < 2:
            continue
        refs = []
        for url, label in re.findall(r"""<a\b[^>]*href=["'](https?://[^"']+)["'][^>]*>(.*?)</a>""",
                                     cells[1], re.I | re.S):
            # These links are supplied by the report. Do not follow them automatically.
            refs.append({"url": html.unescape(url), "label": plain(label)})
        if refs:
            key = plain(cells[0])
            require(key not in table, "Ambiguous source table " + key)
            table[key] = refs
    groups = {}
    items = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), strict=True))
    for item in items:
        require(None not in item and None not in item.values(), "CSV column mismatch " + week)
        require(item["week"] == week, "Wrong CSV week " + week)
        key = item["trend_name"].strip()
        group = groups.setdefault(key, {"trend": key, "references": table.get(key, []), "items": []})
        group["items"].append({k: item[k] for k in ("id", "clothing_item", "styling_rules")})
    return {"week": week, "summary": row["summary"], "report": SITE + "weeks/" + week + ".html",
            "csv": SITE + "data/" + week + ".csv",
            "csv_sha256_lf": hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest(),
            "groups": list(groups.values())}


def validate(data):
    weeks = data["weeks"]
    require(len(weeks) == 5, "Need five weekly reports")
    first = start_of(weeks[0]["week"])
    ids = set()
    urls = set()
    for i, week in enumerate(weeks):
        name = week["week"]
        require(name == iso(first + dt.timedelta(weeks=i)), "Week gap at " + name)
        require(len(week["groups"]) == 5, "Review topic count " + name)
        current = set()
        for group in week["groups"]:
            refs = group["references"]
            require(group["trend"] and group["items"], "Empty topic " + name)
            require(len({urlsplit(r["url"]).hostname for r in refs if r["label"] and
                         urlsplit(r["url"]).scheme in ("https", "http") and urlsplit(r["url"]).hostname}) >= 2,
                    "Check weekly references " + name + " " + group["trend"])
            urls.update(r["url"] for r in refs)
            for item in group["items"]:
                code = item["id"]
                require(item["clothing_item"].strip() and item["styling_rules"].strip(), "Empty item " + code)
                require(code not in ids, "Duplicate item " + code)
                ids.add(code)
                current.add(code)
        expected = {f"{name[5:]}-P{j:03d}" for j in range(1, 21)}
        require(current == expected, "Check item codes/count " + name)
    return ids, urls


def build(source, today):
    def get(name):
        if source:
            return (source / Path(name).name).read_bytes()
        request = Request(SITE + name, headers={"User-Agent": "MiraWeekly/1.4 (+https://github.com/fcsh1526/codex-fittingrooom)"})
        with urlopen(request, timeout=25) as response:
            return response.read()
    weeks = []
    files = {}
    for row in window(json.loads(get("data/index.json")), today):
        w = row["week"]
        raw = get(f"data/{w}.csv")
        page = get(f"weeks/{w}.html").decode("utf-8-sig")
        weeks.append(read_week(row, raw, page))
        files[w] = raw
    data = {"as_of": today.isoformat(), "index": SITE + "data/index.json",
            "evidence": "report_links_only", "weeks": weeks}
    validate(data)
    return data, files


def selections(choices, data):
    lookup = {(w["week"], item["id"]): group for w in data["weeks"]
              for group in w["groups"] for item in group["items"]}
    require(isinstance(choices, list) and choices, "No choices")
    for pick in choices:
        key = (pick["week"], pick["id"])
        require(key in lookup, "Unknown week/item " + str(key))
        for field in ("reel", "reason", "taiwan", "visible_beat", "source_status"):
            require(isinstance(pick[field], str) and pick[field].strip(), "Missing " + field)
        require(pick["source_status"] in ("styling_only", "reviewed"), "Unknown source status")
        if pick["source_status"] == "reviewed":
            sources = pick["reviews"]
            for s in sources:
                require(s["claim"].strip() and s["url"].startswith(("https://", "http://"))
                        and urlsplit(s["url"]).hostname and dt.date.fromisoformat(s["date"]) <= dt.date.today(),
                        "Check source evidence")
            require(len({urlsplit(s["url"]).hostname.removeprefix("www.") for s in sources}) >= 2,
                    "Record two sources for reviewed claims")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--live", action="store_true")
    mode.add_argument("--from-dir", type=Path, help="index.json and YYYY-Wnn.csv/.html")
    mode.add_argument("--catalog", type=Path, default=BUNDLE)
    parser.add_argument("--out", type=Path, help="New directory for a checked snapshot")
    parser.add_argument("--choices", type=Path)
    parser.add_argument("--as-of", type=dt.date.fromisoformat)
    args = parser.parse_args()
    today = args.as_of or dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).date()
    refresh = args.live or args.from_dir is not None
    if refresh:
        data, files = build(args.from_dir, today)
    else:
        require(not args.out, "Use --live or --from-dir to export")
        data = json.loads(args.catalog.read_text(encoding="utf-8-sig"))
    ids, urls = validate(data)
    if args.choices:
        selections(json.loads(args.choices.read_text(encoding="utf-8-sig")), data)
        print("Choice records matched. Editorial review still required.")
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        for week, raw in files.items():
            (args.out / (week + ".csv")).write_bytes(raw)
        (args.out / "trends.json").write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())
    latest = data["weeks"][-1]["week"]
    print("LIVE" if args.live else "SNAPSHOT", data["as_of"], data["weeks"][0]["week"], latest,
          len(ids), "items", len(urls), "distinct URLs. Report links only.")
    if latest != iso(today):
        print("STALE or mismatched reporting week. Expected", iso(today))
        return 3
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError, csv.Error) as error:
        raise SystemExit(f"Research check failed: {error}. Use a dated snapshot explicitly if needed.")
