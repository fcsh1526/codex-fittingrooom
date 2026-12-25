"""Compare a frozen creative brief with a proposed first test. No video inference."""
import argparse
import json
from pathlib import Path


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def audit(brief, trial):
    if not isinstance(brief, dict) or not isinstance(trial, dict):
        raise ValueError("Expected a brief and a trial object")
    if not all(nonempty(brief.get(k)) for k in ("id", "question", "misread")):
        raise ValueError("Brief needs id, question and misread")
    if trial.get("id") != brief["id"]:
        raise ValueError("Different brief revision")
    beats = brief.get("beats")
    if not isinstance(beats, list) or not beats:
        raise ValueError("Missing ordered beats")
    required = {}
    for i, beat in enumerate(beats):
        if not isinstance(beat, dict) or not nonempty(beat.get("key")) or not nonempty(beat.get("see")):
            raise ValueError("Specify a key and visible action per beat")
        if beat["key"] in required or beat.get("link") not in (("start",) if not i else ("same", "cut", "any")):
            raise ValueError("Duplicate beat or invalid shot link")
        required[beat["key"]] = beat
    marks = trial.get("marks")
    if not isinstance(marks, list):
        raise ValueError("Trial needs a marks array")
    found = {}
    last = -1
    for m in marks:
        if not isinstance(m, dict) or m.get("key") not in required or m["key"] in found:
            raise ValueError("Unknown or repeated mark")
        if type(m.get("frame")) is not int or m["frame"] <= last or not nonempty(m.get("shot")) or not nonempty(m.get("visible")):
            raise ValueError("Supply increasing nonnegative frames, shot IDs and visible evidence")
        found[m["key"]] = m
        last = m["frame"]
    errors = []
    previous = None
    for key, beat in required.items():
        mark = found.get(key)
        if not mark:
            errors.append("Missing " + key + " / " + beat["see"])
        elif previous:
            if mark["frame"] <= previous["frame"]:
                errors.append("Out of order " + key)
            same = mark["shot"] == previous["shot"]
            if (beat["link"] == "same" and not same) or (beat["link"] == "cut" and same):
                errors.append("Wrong shot link " + key + " / expected " + beat["link"])
        previous = mark
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("trial", type=Path)
    args = parser.parse_args()
    try:
        errors = audit(*(json.loads(f.read_text(encoding="utf-8-sig")) for f in (args.brief, args.trial)))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(dict(coverage="REVISE" if errors else "LISTED_ONLY", errors=errors,
                          visual_review="pending", audience="untested"), ensure_ascii=False))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
