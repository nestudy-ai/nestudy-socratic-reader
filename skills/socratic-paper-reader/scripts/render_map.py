"""Render one local paper map as a self-contained portrait SVG."""
import argparse
from html import escape
from pathlib import Path
import re
import unicodedata as ud
from xml.etree import ElementTree

SECTIONS = (("问题", "Question"), ("方法", "Method"),
            ("结论", "Conclusion"), ("卡点", "Sticking points"))
COLORS = ("#95f0ce", "#aacfff", "#ffd38a", "#d1bcff")


def lines(text, limit=52):
    row, width = "", 0
    for char in text:
        size = 2 if ud.east_asian_width(char) in "WFA" else 1.25
        if width + size > limit:
            if char in "。，、！？；：）」】,.?!":
                yield row[:-1]
                row = row[-1:]
                width = 2
            else:
                yield row
                row, width = "", 0
        row += char
        width += size
    if row:
        yield row


def parse(text):
    title, parts = "", []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            if len(parts) >= 4 or line[3:] not in SECTIONS[len(parts)]:
                raise ValueError("Expected Question, Method, Conclusion, Sticking points")
            parts.append((line[3:], []))
        elif line.startswith("- ") and parts:
            parts[-1][1].append(line[2:])
    if not title or len(parts) != 4 or any(not items for _, items in parts):
        raise ValueError("Missing title, section or bullet")
    return title, parts


def render(text):
    title, parts = parse(text)
    body = []

    def label(x, y, value, size, color, weight=400, anchor="start"):
        body.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                    f'font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')

    label(72, 84, "NESTUDY    /    PAPER MAP", 24, COLORS[0], 700)
    label(1008, 84, "01 — 04", 24, "#b5c7c8", anchor="end")
    y = 175
    for row in lines(title, 31):
        label(72, y, row, 56, "#f6faf5", 700)
        y += 72
    for i, (name, items) in enumerate(parts):
        color = COLORS[i]
        start = y
        pos = len(body)
        label(104, y + 62, f"0{i + 1}", 26, color, 700)
        label(180, y + 64, name, 34, color, 700)
        y += 125
        for item in items:
            body.append(f'<circle cx="120" cy="{y-10}" r="5" fill="{color}"/>')
            text, marker, locator = item.rpartition("（PDF ")
            for row in lines(text if marker else item):
                label(148, y, row, 30, "#f2f6f6")
                y += 48
            if marker:
                for row in lines("PDF " + locator.rstrip("）"), 64):
                    label(148, y - 6, row, 23, "#b5c7c8")
                    y += 36
            y += 14
        body.insert(pos, f'<rect x="70" y="{start}" width="940" height="{y-start}" '
                         'rx="30" fill="#172c32" stroke="#345057"/>')
        y += 24
    label(1008, y + 30, "Made with Nestudy Socratic Reader", 21, "#b5c7c8", anchor="end")
    h = y + 84
    svg = "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" '
        f'viewBox="0 0 1080 {h}" role="img" font-family="Arial, PingFang SC, '
        'Microsoft YaHei, Noto Sans CJK SC, sans-serif">',
        f'<title>{escape(title)}</title>',
        '<rect width="100%" height="100%" fill="#0b1b20"/>', *body, '</svg>', ''])
    ElementTree.fromstring(svg)
    return svg


def save(folder):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,95}", folder):
        raise ValueError("Use a short ASCII paper slug")
    root = Path.cwd().resolve() / "socratic-notes"
    directory = root / folder
    source = directory / "map.md"
    target = directory / "paper-map.svg"
    for path in (root, directory, source, target):
        if path.is_symlink() or path.resolve() != path:
            raise ValueError("Linked paths are not allowed")
    if target.exists() and (not target.is_file() or target.stat().st_nlink != 1):
        raise ValueError("Expected a regular standalone file")
    svg = render(source.read_text(encoding="utf-8-sig"))
    target.write_text(svg, encoding="utf-8", newline="\n")
    return target


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("slug", help="subdirectory name under socratic-notes")
    try:
        print(save(cli.parse_args().slug))
    except (ValueError, OSError, ElementTree.ParseError) as exc:
        cli.error(str(exc))
