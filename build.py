#!/usr/bin/env python3
"""Builds index.html from template.html and data/menu.py. No dependencies."""
import hashlib, html, pathlib, re
from data.menu import MENU, LUNCH, CATERING, PHOTOS, START, PROTEINS, IMG

ROOT = pathlib.Path(__file__).parent
e = html.escape


def money(p):
    return " / ".join("$" + part.strip() for part in p.split("/"))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


BY_NAME = {d[0]: d for _, _, _, items in MENU for d in items}
for name in [*PHOTOS, *START]:
    assert name in BY_NAME, "unknown dish: " + name


def dish(d):
    name, price, desc, protein = d
    pro = '<span class="pro">your protein</span>' if protein else ""
    desc = f"<p>{e(desc)}</p>" if desc else ""
    photo, cls = "", ""
    if name in PHOTOS:
        cls = ' class="has-photo"'
        photo = (f'<a class="thumb" href="{IMG.format(PHOTOS[name])}" target="_blank" rel="noopener" aria-label="Photo of {e(name)}">'
                 f'<img src="{IMG.format(PHOTOS[name])}" width="80" height="80" loading="lazy" alt=""></a>')
    return (f'<li id="d-{slug(name)}"{cls}>{photo}<div class="top"><h4>{e(name)}</h4>'
            f'<span class="price">{money(price)}</span></div>{pro}{desc}</li>')


menu = "".join(
    f'<section class="cat" id="m-{k}" aria-labelledby="h-{k}"><h3 id="h-{k}">{e(n)}</h3>'
    + (f'<p class="catnote">{e(note)}</p>' if note else "")
    + f'<ul>{"".join(dish(d) for d in items)}</ul></section>'
    for k, n, note, items in MENU)
tabs = "".join(f'<button type="button" data-cat="m-{k}">{e(n)}</button>' for k, n, _, _ in MENU)

lunch = "".join(
    f'<div class="tier"><p class="tier-price">${p}</p><ul>' + "".join(f"<li>{e(n)}</li>" for n in names) + "</ul></div>"
    for p, names in LUNCH)
lunch += '<p class="tier-note">Choose chicken, pork, tofu or vegetables. Beef or shrimp costs more.</p>'

catering = "".join(
    f"<div><h3>{e(g)}</h3><dl>"
    + "".join(f'<div><dt>{e(n)}<small>{e(s)}</small></dt><dd data-price="{p}">${p}</dd></div>' for n, s, p in items)
    + "</dl></div>" for g, items in CATERING)


def card(name):
    _, price, _, protein = BY_NAME[name]
    return (f'<li><a href="#d-{slug(name)}" data-dish="d-{slug(name)}"><img src="{IMG.format(PHOTOS[name])}" width="800" height="800" loading="lazy" alt="{e(name)}">'
            f'<span class="name">{e(name)}</span><span class="price">{money(price)}</span></a></li>')


start = "".join(card(n) for n in START)

page = (ROOT / "template.html").read_text(encoding="utf-8")
for key, val in {"MENU": menu, "TABS": tabs, "LUNCH": lunch, "CATERING": catering,
                 "START": start, "PROTEINS": e(PROTEINS.lower())}.items():
    page = page.replace("{{" + key + "}}", val)
assert "{{" not in page, "unfilled template slot"
# Version the stylesheet and script so a returning visitor never mixes a new page with a cached old file.
for asset in ("styles.css", "script.js"):
    stamp = hashlib.sha1((ROOT / asset).read_bytes()).hexdigest()[:8]
    assert f'"{asset}"' in page, "missing link to " + asset
    page = page.replace(f'"{asset}"', f'"{asset}?v={stamp}"')

(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"index.html: {sum(len(c[3]) for c in MENU)} menu items")
