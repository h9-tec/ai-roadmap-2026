#!/usr/bin/env python3
"""Validate local Markdown links/fragments, HTML assets and the recommended route."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ROUTE = [
    "01-foundations/README.md", "02-llm-engineering/README.md",
    "03-evaluation/README.md", "04-agents/README.md",
    "05-production/README.md", "careers/README.md",
]


def headings(path):
    anchors, counts = set(), {}
    for line in path.read_text().splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        label = re.sub(r"[^\w\s-]", "", match[1].lower()).replace(" ", "-")
        counter = counts.get(label, 0)
        counts[label] = counter + 1
        anchors.add(label if counter == 0 else f"{label}-{counter}")
    return anchors


def validate():
    errors = []
    files = [p for p in ROOT.rglob("*.md") if not any(part.startswith(".") for part in p.relative_to(ROOT).parts)]
    count = 0
    for file in files:
        source = file.read_text()
        # Ignore fenced examples; Markdown links and HTML URLs in prose/assets.
        prose = re.sub(r"(?ms)^\x60\x60\x60.*?^\x60\x60\x60\s*$", "", source)
        candidates = re.findall(r"\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", prose)
        candidates += re.findall(r'\b(?:src|href)="([^"]+)"', prose)
        for link in candidates:
            u=urlsplit(link)
            if u.scheme or u.netloc:
                continue
            dest=(file.parent/unquote(u.path)).resolve() if u.path else file
            count += 1
            if not dest.is_relative_to(ROOT) or not dest.exists():
                errors.append(f"{file.relative_to(ROOT)} -> {link}: missing or outside repo")
            elif u.fragment and dest.suffix==".md" and unquote(u.fragment) not in headings(dest):
                errors.append(f"{file.relative_to(ROOT)} -> {link}: missing heading")
    for current,nxt in zip(ROUTE,ROUTE[1:]):
        path=ROOT/current
        tail=path.read_text().split("## Next")[-1]
        links=re.findall(r"\]\(([^)]+)\)",tail)
        if len(links)!=1 or (path.parent/links[0]).resolve()!=ROOT/nxt:
            errors.append(f"Wrong Next link: {current}, expected {nxt}")
    root_text=(ROOT/"README.md").read_text()
    route_table=root_text.split("| Layer |")[1].split("Total:")[0]
    if sorted(ROUTE[:-1],key=route_table.index)!=ROUTE[:-1]:
        errors.append("Root table order inconsistent")
    for name in ("cover","route","planner","titles","fde","gulf",*[f"line-{i}" for i in range(1,6)]):
        try: ET.parse(ROOT/"assets"/f"{name}.svg")
        except ET.ParseError as e: errors.append(f"Invalid SVG {name}: {e}")
    for name in ("cover","route"):
        svg=(ROOT/"assets"/f"{name}.svg").read_text()
        if svg.index(">Evaluation</text>")>svg.index(">Agents</text>"):
            errors.append(f"{name}: sequence wrong")
    for i,label in [(3,"Evaluation"),(4,"Agents")]:
        svg=(ROOT/"assets"/f"line-{i}.svg").read_text()
        if f">{label}</text>" not in svg:
            errors.append(f"Stale line-{i}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {count} local references, five Next transitions and 11 SVGs")
if __name__ == "__main__": validate()
