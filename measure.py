#!/usr/bin/env python3
"""Measure the Lumo homepage: viewport, JSON-LD, and head counts.

Usage: python3 measure.py [lumo_as_given.html] [live.html] [lumo_measured.html]
Defaults read the files beside this script (live.html is the freshly fetched
copy of https://lumo.proton.me/ saved at audit time).

What it checks, in Luke's measuring-instrument sense:
  1. The viewport meta — how the page measures itself on a device. The content
     attribute must carry all five directives; anything outside it is lost.
  2. The JSON-LD block — it must parse as JSON; bent quotes break it.
  3. Head measurements — title/description character counts, tag counts.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
BENT = "“”‘’"


def viewport_of(html):
    m = re.search(r'<meta name="viewport"[^>]*>', html)
    if not m:
        return None, None
    tag = m.group(0)
    c = re.search(r'content="([^"]*)"', tag)
    return tag, (c.group(1) if c else None)


def ld_json_of(html):
    m = re.search(r'<script type="application/ld\+json[^>]*>(.*?)</script>',
                  html, re.S)
    return m.group(1) if m else None


def straighten(s):
    return s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")


def report(name, html):
    print(f"--- {name} ({len(html)} bytes) ---")
    tag, content = viewport_of(html)
    print("viewport tag:", tag)
    print("viewport content attr:", repr(content))
    if content:
        print("viewport directives:", [p.strip() for p in content.split(",")])
    ld = ld_json_of(html)
    print("JSON-LD block:", len(ld) if ld else 0, "bytes")
    if ld is None:
        print("JSON-LD: NOT FOUND")
    else:
        try:
            d = json.loads(ld)
            print("JSON-LD: PARSES, graph nodes:",
                  len(d.get("@graph", [])),
                  [n.get("@type") for n in d.get("@graph", [])])
        except Exception as e:
            print("JSON-LD: FAILS ->", str(e)[:100])
    print("bent quotes:", sum(html.count(c) for c in BENT))
    title = re.search(r"<title>(.*?)</title>", html)
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    if title:
        print("title chars:", len(title.group(1)))
    if desc:
        print("description chars:", len(desc.group(1)))
    print("meta tags:", len(re.findall(r"<meta ", html)),
          "| link tags:", len(re.findall(r"<link ", html)),
          "| script tags:", len(re.findall(r"<script ", html)))


def main():
    given = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "lumo_as_given.html"
    live = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "lumo_live.html"
    fixed = Path(sys.argv[3]) if len(sys.argv) > 3 else HERE / "lumo_measured.html"
    for path in (given, live, fixed):
        if path.exists():
            report(path.name, path.read_text())
        else:
            print(f"--- {path.name}: not present ---")
    if given.exists() and live.exists():
        g = straighten(given.read_text())
        print("given == live after straightening quotes:",
              g == live.read_text())


if __name__ == "__main__":
    main()
