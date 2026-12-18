#!/usr/bin/env python3
"""Count a run sheet and show which gaps touch the most answers.

    python3 scorecard.py runs.csv --business "Acme" --site acme.com --rival-site rival.com

Standard library only, Python 3.8 or newer. It reads one CSV, prints Markdown and
changes nothing. It counts what the sheet says. It can't tell you why an answer
left someone out.
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from urllib.parse import parse_qsl, urlencode, urlsplit

FIELDS = ("mentioned", "cited", "recommended")
MIXABLE = ("model", "market", "language", "settings")
GAPS = ("wrong_fact", "cannot_serve", "no_winner", "cited_not_chosen", "named_not_chosen", "not_seen", "unknown")
NOT_WORKED_OUT = "not worked out"
NONE = "none"
WORDINGS = ("trade", "everyday")


def cell(row, name):
    return (row.get(name) or "").strip()


def answer(row, name):
    value = cell(row, name).lower()
    return value if value in ("yes", "no") else "unknown"


def items(text):
    return [part.strip() for part in text.split(" ; ") if part.strip() and part.strip().lower() != NONE]


def is_none(text):
    """True when the sheet says outright that there was nothing, not that it wasn't recorded."""
    return text.strip().lower() == NONE


def host(url):
    name = (urlsplit(url if "//" in url else "//" + url).hostname or "").lower()
    return name[4:] if name.startswith("www.") else name


def page(url):
    """The same page with tracking and the fragment removed."""
    parts = urlsplit(url)
    query = urlencode([(k, v) for k, v in parse_qsl(parts.query) if not k.lower().startswith("utm_")])
    return host(url) + parts.path.rstrip("/") + ("?" + query if query else "")


def belongs(url, sites):
    return any(host(url) == s or host(url).endswith("." + s) for s in sites)


def names(text, business):
    return re.search(r"(?<!\w)" + re.escape(business) + r"(?!\w)", text, re.I) is not None


def load(rows, business):
    """One row per answer for this business, plus what was removed."""
    groups = defaultdict(list)
    for number, row in enumerate(rows, 1):
        if cell(row, "business").lower() == business.lower():
            groups[cell(row, "run_id") or f"row {number}"].append(row)
    kept, repeats, conflicts = [], 0, []
    for run_id, same in groups.items():
        if len({tuple(answer(r, f) for f in FIELDS) for r in same}) > 1:
            conflicts.append(run_id)
            continue
        repeats += len(same) - 1
        kept.append(same[0])
    return kept, repeats, conflicts


def gap(row):
    """Why this answer didn't recommend the business, and whether the sheet said so.

    Returns (None, False) when the answer did recommend it or that isn't known.
    Never guesses cannot_serve: that needs the business's own terms.
    """
    if answer(row, "recommended") != "no":
        return None, False
    label = cell(row, "gap").lower().replace("-", "_").replace(" ", "_")
    if label in GAPS:
        return label, False
    if answer(row, "correct") == "no":
        return "wrong_fact", True
    if is_none(cell(row, "recommended_instead")):
        return "no_winner", True
    if not cell(row, "recommended_instead"):
        return NOT_WORKED_OUT, True  # nobody recommended, or nobody recorded it
    if answer(row, "cited") == "yes":
        return "cited_not_chosen", True
    if answer(row, "mentioned") == "yes":
        return "named_not_chosen", True
    if answer(row, "mentioned") == "no" and answer(row, "cited") == "no":
        return "not_seen", True
    return NOT_WORKED_OUT, True


def tally(rows, field):
    count = Counter(answer(r, field) for r in rows)
    known = count["yes"] + count["no"]
    text = f"{count['yes']} of {known}" if known else "unknown"
    if known >= 20:
        text += f" ({100 * count['yes'] / known:.1f}%)"
    if known and count["unknown"]:
        text += f", {count['unknown']} unknown"
    return text


def table(heads, rows):
    clean = [[str(c).replace("|", "\\|") for c in row] for row in rows]
    return ["| " + " | ".join(heads) + " |", "|" + "---|" * len(heads)] + [
        "| " + " | ".join(row) + " |" for row in clean]


def report(rows, business, sites=(), rival_sites=(), top=10):
    sites = [host(s) for s in sites]
    skip = sites + [host(s) for s in rival_sites]
    kept, repeats, conflicts = load(rows, business)
    if not kept:
        return f"No countable rows for {business}."
    branded = [r for r in kept if names(cell(r, "question"), business)]
    open_rows = [r for r in kept if not names(cell(r, "question"), business)]
    dates = sorted(filter(None, (cell(r, "date") for r in kept)))
    out = [f"# Scorecard for {business}", "",
           f"{len(kept)} answers" + (f", {dates[0]} to {dates[-1]}" if dates else ", dates unknown")
           + f". {len(open_rows)} to questions without the business name, {len(branded)} to questions with it.", ""]

    heads = ["Assistant", "Answers", "Named", "Own site cited", "Recommended"]
    groups = defaultdict(list)
    for r in open_rows:
        groups[cell(r, "assistant") or "unknown"].append(r)
    lines = [[name, len(g)] + [tally(g, f) for f in FIELDS]
             for name, g in sorted(groups.items(), key=lambda x: (-len(x[1]), x[0]))]
    if len(groups) > 1:
        lines.append(["All", len(open_rows)] + [tally(open_rows, f) for f in FIELDS])
    if branded:
        lines.append(["Questions with the name in them", len(branded)] + [tally(branded, f) for f in FIELDS])
    out += table(heads, lines) + [""]

    brands, saved = Counter(), 0
    for r in open_rows:
        found = {b.lower(): b for b in items(cell(r, "brands_named"))}
        saved += bool(found) or is_none(cell(r, "brands_named"))
        for key in found:
            brands[key] += 1
    shown = {b.lower(): b for r in open_rows for b in items(cell(r, "brands_named"))}
    if brands:
        out += ["## Who gets named", ""] + table(["Brand", "Answers naming it, of those with saved names"], [
            [shown[k], f"{n} of {saved}"] for k, n in sorted(brands.items(), key=lambda x: (-x[1], x[0]))[:top]]) + [""]

    questions = defaultdict(list)
    for r in open_rows:
        questions[cell(r, "question")].append(r)
    missed = [(sum(answer(r, "mentioned") == "no" for r in g), q, g) for q, g in questions.items()]
    missed = [m for m in sorted(missed, key=lambda x: (-x[0], x[1])) if m[0]]
    if missed:
        out += ["## Questions that leave you out", ""] + table(
            ["Question", "Answers without you", "Own site cited"],
            [[q, f"{n} of {sum(answer(r, 'mentioned') != 'unknown' for r in g)}", tally(g, "cited")]
             for n, q, g in missed[:top]]) + [""]

    pages, asked, behind = Counter(), defaultdict(set), defaultdict(set)
    without = [r for r in open_rows if answer(r, "mentioned") == "no" and gap(r)[0] != "cannot_serve"]
    for number, r in enumerate(without):
        for url in {page(u) for u in items(cell(r, "all_sources")) if not belongs(u, skip)}:
            pages[url] += 1
            asked[url].add(cell(r, "question"))
            behind[url].add(number)
    repeated = [(u, n) for u, n in sorted(pages.items(), key=lambda x: (-x[1], x[0])) if n > 1]
    if repeated:
        linked = sum(bool(items(cell(r, "all_sources"))) for r in without)
        out += ["## Outside pages behind those answers", "",
                f"Cited more than once, out of {linked} answers without you that have saved links. "
                "Open each one to see whether you're on it. The running total counts each answer once.", ""]
        covered, lines = set(), []
        for u, n in repeated[:top]:
            covered |= behind[u]
            lines.append([u, n, len(asked[u]), len(covered)])
        out += table(["Page", "Answers", "Questions", "Running total"], lines) + [""]

    reasons, guessed = defaultdict(list), 0
    for r in open_rows:
        label, worked_out = gap(r)
        if label:
            reasons[label].append(r)
            guessed += worked_out and label != NOT_WORKED_OUT
    if reasons:
        total = sum(len(g) for g in reasons.values())
        out += ["## Why answers left you out", "",
                f"{total} answers didn't recommend you. Worked out from the other columns: {guessed}. "
                "Check those before acting. `cannot_serve` isn't an opportunity and is never worked out. "
                f"Fill the gap column for rows marked \"{NOT_WORKED_OUT}\".", ""]
        out += table(["Gap", "Answers", "Questions"], [
            [label, len(reasons[label]), len({cell(r, "question") for r in reasons[label]})]
            for label in GAPS + (NOT_WORKED_OUT,) if label in reasons]) + [""]

    worded = [r for r in open_rows if cell(r, "wording").lower() in WORDINGS]
    if worded:
        sides = defaultdict(set)
        for r in worded:
            if cell(r, "pair"):
                sides[cell(r, "pair")].add(cell(r, "wording").lower())
        pairs = {p for p, s in sides.items() if len(s) == 2}
        matched = [r for r in worded if cell(r, "pair") in pairs]
        out += ["## Trade words and everyday words", ""]
        if pairs:
            out += [f"Only questions from the {len(pairs)} pair(s) asked both ways are compared.", ""]
            out += table(["Wording", "Answers", "Named", "Recommended"], [
                [w, len(g), tally(g, "mentioned"), tally(g, "recommended")]
                for w in WORDINGS for g in [[r for r in matched if cell(r, "wording").lower() == w]]]) + [""]
        else:
            out += ["No pair has answers for both wordings yet, so there's nothing to compare.", ""]

    notes = []
    same = [r for r in kept if cell(r, "note").lower().startswith("same name")]
    if same:
        notes.append(f"{len(same)} answer(s) described another company with the same name. Check them for mix-ups.")
    split = defaultdict(Counter)
    for r in open_rows:
        split[tuple(cell(r, k) for k in ("question", "assistant") + MIXABLE)][answer(r, "mentioned")] += 1
    disagree = sorted({key[0] for key, c in split.items() if c["yes"] and c["no"]})
    if disagree:
        notes.append(f"{len(disagree)} question(s) got different results when asked again under the same settings: "
                     + "; ".join(disagree[:5]) + ("; and more" if len(disagree) > 5 else "")
                     + ". Report them as counts, not yes or no.")
    if repeats:
        notes.append(f"Removed {repeats} repeated row(s).")
    if conflicts:
        notes.append("Left out answers whose rows disagree: " + ", ".join(conflicts) + ".")
    mixed = [name for name in MIXABLE if len({cell(r, name) for r in kept}) > 1]
    if mixed:
        notes.append("Totals mix more than one " + ", ".join(mixed) + ". Don't read them as a trend.")
    if len(open_rows) < 20:
        notes.append("Fewer than 20 answers. Use the counts, not a rate.")
    return "\n".join(out + [f"- {n}" for n in notes]).rstrip()


def main():
    parser = argparse.ArgumentParser(description="Count a run sheet for one business.")
    parser.add_argument("sheet", help="CSV in the run sheet format")
    parser.add_argument("--business", required=True, help="the name in the business column")
    parser.add_argument("--site", action="append", default=[], help="your own domain; repeat for more")
    parser.add_argument("--rival-site", action="append", default=[], help="a competitor's domain, or any site to leave out; repeat for more")
    args = parser.parse_args()
    with open(args.sheet, encoding="utf-8-sig", newline="") as stream:
        print(report(list(csv.DictReader(stream)), args.business, args.site, args.rival_site))


if __name__ == "__main__":
    sys.exit(main())
