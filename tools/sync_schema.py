#!/usr/bin/env python3
"""Stamp the shared business structured data into every page.

The site has no build step or shared layout, so the site-wide LocalBusiness
JSON-LD lives in ONE file, tools/business-schema.json, and this script copies
it into each page between the "business-schema" marker comments.

To change the Google rating, hours, service-area towns or any other business
detail: edit tools/business-schema.json, then run from the repo root:

    python3 tools/sync_schema.py          # rewrite the pages
    python3 tools/sync_schema.py --check  # report pages that are out of date

It also keeps the "provider" and "areaServed" of each page's Service block in
step with the business block.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "tools" / "business-schema.json"
START = "<!-- business-schema:start (generated from tools/business-schema.json; edit that file, then run python3 tools/sync_schema.py) -->"
END = "<!-- business-schema:end -->"
MARKED = re.compile(r"[ \t]*<!-- business-schema:start.*?<!-- business-schema:end -->", re.S)
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def block(data, indent="  "):
    # One top-level property per line keeps the pages compact but diffable.
    rows = ",\n".join(
        f"{indent}  {json.dumps(key)}: {json.dumps(value, ensure_ascii=False)}"
        for key, value in data.items()
    )
    return f'{indent}<script type="application/ld+json">\n{indent}{{\n{rows}\n{indent}}}\n{indent}</script>'


def main():
    check = "--check" in sys.argv
    business = json.loads(SOURCE.read_text(encoding="utf-8"))
    provider = {k: business[k] for k in ("@type", "@id", "name", "telephone", "address")}
    stale = []

    def sync_service(match):
        data = json.loads(match.group(2))
        if data.get("@type") != "Service":
            return match.group(0)
        data["provider"] = provider
        data["areaServed"] = business["areaServed"]
        return block(data).lstrip()

    for page in sorted(ROOT.glob("*.html")):
        old = page.read_text(encoding="utf-8")
        if "business-schema:start" not in old:
            continue
        marked = f"  {START}\n{block(business)}\n  {END}"
        new = MARKED.sub(lambda _: marked, old, count=1)
        head, sep, rest = new.partition(END)
        new = head + sep + LD.sub(sync_service, rest)
        if new != old:
            stale.append(page.name)
            if not check:
                page.write_text(new, encoding="utf-8")

    if check and stale:
        print("Out of date: " + ", ".join(stale))
        return 1
    print(("Would update" if check else "Updated") + ": " + (", ".join(stale) or "nothing"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
