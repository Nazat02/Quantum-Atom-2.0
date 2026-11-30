#!/usr/bin/env python3
"""
Quantum Atom 2.0 - SEO build.

Single source of truth for everything search-related. Re-runnable and idempotent:

    python3 tools/build_seo.py            # rebuild everything
    python3 tools/seo_audit.py            # verify the result

What it does
  1. Reads the element table and configuration exceptions straight out of simulation.html,
     so the generated pages can never drift from what the simulator shows.
  2. Generates elements.html (hub) and element/<name>.html (118 crawlable pages).
  3. Injects a marked SEO block (canonical, robots, Open Graph, Twitter, JSON-LD) into
     index.html, simulation.html and nucleus_explorer.html, plus a crawlable fallback
     for the two canvas apps. Existing blocks are replaced, never duplicated.
  4. Writes sitemap.xml, robots.txt, manifest.webmanifest, 404.html and the share/icon images.

Environment
  QA_BASE_URL  public site root (default: the GitHub Pages URL). Change it when you move to a custom domain.
  QA_LASTMOD   ISO date used for <lastmod>/dateModified (default: today).

No runtime dependency is added to the site: the output is plain static HTML.
"""
from __future__ import annotations

import datetime
import html
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = os.environ.get("QA_BASE_URL", "https://nazat02.github.io/Quantum-Atom-2.0/").rstrip("/") + "/"
LASTMOD = os.environ.get("QA_LASTMOD", datetime.date.today().isoformat())
LAUNCH = "2026-09-30"
SITE = "Quantum Atom 2.0"
AUTHOR = "Md. Shaikhul Hadis Nazat"
AUTHOR_URL = "https://github.com/nazat02"
OG_IMAGE = BASE + "og-image.png"
OG_ALT = "Quantum Atom 2.0: a 3D atom drawn as a glowing probability cloud"

PAGES = {
    "index.html": {
        "url": BASE,
        "title": "Quantum Atom 2.0 — Free 3D Atom Simulator, All 118 Elements",
        "desc": "Explore all 118 elements as true 3D orbital clouds. A free in-browser atom simulator and nucleus explorer, from electron shells down to quarks. No install.",
    },
    "simulation.html": {
        "url": BASE + "simulation.html",
        "title": "3D Atom Simulator: All 118 Elements | Quantum Atom 2.0",
        "desc": "Rotate any element from hydrogen to oganesson as a true orbital-shaped 3D probability cloud. See electron configurations, excited states and photons. Free, in your browser.",
    },
    "nucleus_explorer.html": {
        "url": BASE + "nucleus_explorer.html",
        "title": "3D Nucleus Explorer: Protons to Quarks | Quantum Atom 2.0",
        "desc": "Zoom from the atom into the nucleus, through protons and neutrons to quarks and on to the Planck length. A free interactive 3D nucleus explorer that runs in your browser.",
    },
}

CATEGORY_LABEL = {
    "nonmetal": "Reactive Nonmetal", "noble": "Noble Gas", "alkali": "Alkali Metal", "alkaline": "Alkaline Earth Metal",
    "metalloid": "Metalloid", "halogen": "Halogen", "posttransition": "Post-Transition Metal",
    "transition": "Transition Metal", "lanthanide": "Lanthanide", "actinide": "Actinide",
}
CATEGORY_BLURB = {
    "nonmetal": "reactive nonmetals tend to gain or share electrons when they form bonds",
    "noble": "noble gases have a full outer shell, which is why they are so unreactive",
    "alkali": "alkali metals have a single electron in their outermost s orbital, which they give up easily",
    "alkaline": "alkaline earth metals have two electrons in their outermost s orbital",
    "metalloid": "metalloids sit on the border between metals and nonmetals and show properties of both",
    "halogen": "halogens are one electron short of a full outer p subshell, so they react readily by gaining one",
    "posttransition": "post-transition metals are the relatively soft metals to the right of the transition metals",
    "transition": "transition metals are the d-block metals found in the middle of the periodic table",
    "lanthanide": "lanthanides form the period-6 series in which the 4f subshell is progressively filled",
    "actinide": "actinides form the period-7 series in which the 5f subshell is progressively filled",
}
ALT_NAMES = {"Aluminium": "Aluminum", "Caesium": "Cesium", "Sulfur": "Sulphur"}
RADIOACTIVE = {43, 61} | set(range(84, 119))  # elements with no stable isotope
FILL_ORDER = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (4, 0), (3, 2), (4, 1), (5, 0), (4, 2), (5, 1), (6, 0),
              (4, 3), (5, 2), (6, 1), (7, 0), (5, 3), (6, 2), (7, 1)]
CAP = {0: 2, 1: 6, 2: 10, 3: 14}
LBL = {0: "s", 1: "p", 2: "d", 3: "f"}
SHAPE = {"s": "spherical", "p": "dumbbell-shaped", "d": "lobed", "f": "intricately multi-lobed"}
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
NOBLE_CORES = [(2, "He"), (10, "Ne"), (18, "Ar"), (36, "Kr"), (54, "Xe"), (86, "Rn")]


# ----------------------------------------------------------------------------------------------
# Element data (parsed from the simulator so the two never disagree)
# ----------------------------------------------------------------------------------------------
def load_elements():
    src = (ROOT / "simulation.html").read_text(encoding="utf-8")
    start = src.index("const RAW_ELEMENTS")
    block = src[start:src.index("];", start)]
    rows = re.findall(r"\[(\d+),'([A-Za-z]+)','([A-Za-z]+)',([\d.]+),(\d+),'([a-z]+)'\]", block)
    assert len(rows) == 118, f"expected 118 elements, parsed {len(rows)}"
    ex_start = src.index("const CONFIG_EXCEPTIONS")
    ex_block = src[ex_start:src.index("};", ex_start)]
    exceptions = {}
    for z, body in re.findall(r"(\d+):\{([^}]*)\}", ex_block):
        exceptions[int(z)] = {k: int(v) for k, v in re.findall(r"'(\d+[spdf])':(\d+)", body)}

    def config(z, use_exceptions=True):
        remaining, subs = z, []
        for n, l in FILL_ORDER:
            if remaining <= 0:
                break
            take = min(CAP[l], remaining)
            subs.append([n, l, take])
            remaining -= take
        if use_exceptions and z in exceptions:
            for key, cnt in exceptions[z].items():
                n, lab = int(key[:-1]), key[-1]
                l = "spdf".index(lab)
                hit = next((s for s in subs if s[0] == n and s[1] == l), None)
                if hit:
                    hit[2] = cnt
                elif cnt > 0:
                    subs.append([n, l, cnt])
        return sorted((s for s in subs if s[2] > 0), key=lambda s: (s[0], s[1]))

    def fmt(subs):
        return " ".join(f"{n}{LBL[l]}{str(c).translate(SUP)}" for n, l, c in subs)

    els = []
    for z, sym, name, mass, a, cat in rows:
        z, a = int(z), int(a)
        full = config(z)
        core_z = max((c for c, _ in NOBLE_CORES if c < z), default=0)
        if core_z:
            core_sym = dict(NOBLE_CORES)[core_z]
            core = {(n, l): c for n, l, c in config(core_z)}
            for n, l, c in full:
                assert c >= core.get((n, l), 0), (sym, n, l)
            rest = [s for s in full if s[2] != core.get((s[0], s[1]), 0)]
            condensed = f"[{core_sym}] {fmt(rest)}"
        else:
            condensed = fmt(full)
        shells = {}
        for n, _, c in full:
            shells[n] = shells.get(n, 0) + c
        els.append({
            "Z": z, "sym": sym, "name": name, "mass": mass, "A": a, "cat": cat, "slug": name.lower(),
            "full": fmt(full), "condensed": condensed, "shells": shells,
            "types": sorted({LBL[l] for _, l, _ in full}, key="spdf".index),
            "nmax": max(n for n, _, _ in full),
            "plain": fmt(config(z, False)) if z in exceptions else None,
            "period": period(z), "group": group(z),
        })
    return els


def period(z):
    for i, top in enumerate((2, 10, 18, 36, 54, 86, 118), 1):
        if z <= top:
            return i


def group(z):
    if z == 1: return 1
    if z == 2: return 18
    if 3 <= z <= 4: return z - 2
    if 5 <= z <= 10: return z + 8
    if 11 <= z <= 12: return z - 10
    if 13 <= z <= 18: return z
    if 19 <= z <= 54: return z - 18 if z <= 36 else z - 36
    if 55 <= z <= 56: return z - 54
    if 72 <= z <= 86: return z - 68
    if 87 <= z <= 88: return z - 86
    if 104 <= z <= 118: return z - 100
    return None  # lanthanide / actinide series (group is not assigned)


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


# ----------------------------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------------------------
esc = html.escape


def jsonld(obj):
    return ('<script type="application/ld+json">'
            + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>")


def person():
    return {"@type": "Person", "@id": BASE + "#author", "name": AUTHOR, "url": AUTHOR_URL, "sameAs": [AUTHOR_URL]}


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}


def social_meta(title, desc, url):
    t, d = esc(title, quote=True), esc(desc, quote=True)
    return f"""<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="application-name" content="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(OG_ALT, quote=True)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="{esc(OG_ALT, quote=True)}">"""


def web_app(url, name, desc, features):
    return {
        "@type": "WebApplication", "@id": url + "#app", "name": name, "url": url, "description": desc,
        "applicationCategory": "EducationalApplication", "applicationSubCategory": "Physics and chemistry simulation",
        "operatingSystem": "Any (modern web browser)", "browserRequirements": "Requires JavaScript and WebGL",
        "softwareVersion": "2.0", "inLanguage": "en", "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": {"@id": BASE + "#author"}, "datePublished": LAUNCH, "dateModified": LASTMOD,
        "image": OG_IMAGE, "featureList": features,
    }


# ----------------------------------------------------------------------------------------------
# Shared static-page chrome (element pages, hub, 404)
# ----------------------------------------------------------------------------------------------
CSS = """
:root{color-scheme:dark;--bg:#000;--tx:#f5f5f7;--mu:#a1a1a6;--ac:#0a84ff;--ac2:#5aa9ff;--ac3:#b9dbff;--card:rgba(255,255,255,.06);--bd:rgba(255,255,255,.12)}
*{box-sizing:border-box}html{background:#000}
body{margin:0;background:#000;color:var(--tx);font:16px/1.65 Inter,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-text-size-adjust:100%}
a{color:var(--ac2);text-underline-offset:3px}a:hover{color:var(--ac3)}
.top{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:14px max(20px,env(safe-area-inset-right)) 14px max(20px,env(safe-area-inset-left));border-bottom:1px solid var(--bd);background:rgba(0,0,0,.72);-webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);position:sticky;top:0;z-index:5}
.brand{display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font-weight:700;letter-spacing:.02em}
.brand svg{width:28px;height:28px}.top nav{display:flex;gap:18px;flex-wrap:wrap}.top nav a{color:var(--mu);text-decoration:none;font-size:15px}.top nav a:hover{color:var(--tx)}
main.wide{max-width:1180px}main{max-width:920px;margin:0 auto;padding:28px 20px 56px}
.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:0 0 18px;padding:0;color:var(--mu);font-size:14px}
.crumbs li+li::before{content:"/";margin-right:6px;opacity:.5}.crumbs a{color:var(--mu)}
h1{font-size:clamp(30px,6vw,46px);line-height:1.12;margin:0 0 14px;letter-spacing:-.01em}h1 span{display:block;font-size:.52em;font-weight:500;color:var(--mu);margin-top:6px}
h2{font-size:22px;margin:38px 0 12px}p{margin:0 0 14px}.lede{font-size:18px;color:#d8d8dc}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0 6px}
.btn{display:inline-block;padding:12px 20px;border-radius:14px;background:var(--ac);color:#fff;text-decoration:none;font-weight:600}.btn:hover{color:#fff;filter:brightness(1.12)}
.btn.alt{background:var(--card);border:1px solid var(--bd);color:var(--tx)}
.glass{background:var(--card);border:1px solid var(--bd);border-radius:18px;-webkit-backdrop-filter:blur(24px);backdrop-filter:blur(24px)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:0}
.facts div{padding:14px 16px}.facts dt{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mu)}.facts dd{margin:2px 0 0;font-size:19px;font-weight:600}
.cfg{font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace;font-size:18px;padding:14px 16px;overflow-x:auto;white-space:nowrap}
.shells{display:flex;gap:8px;flex-wrap:wrap;list-style:none;padding:0;margin:12px 0 0}.shells li{padding:6px 12px;border-radius:999px;border:1px solid var(--bd);font-size:14px;color:var(--mu)}.shells b{color:var(--tx)}
details{padding:14px 18px;margin:0 0 10px}summary{cursor:pointer;font-weight:600}details p{margin:10px 0 0;color:#d0d0d5}
.rel{display:flex;gap:8px;flex-wrap:wrap;list-style:none;padding:0;margin:0}.rel a{display:block;padding:8px 14px;border-radius:12px;background:var(--card);border:1px solid var(--bd);text-decoration:none;color:var(--tx);font-size:15px}.rel a:hover{border-color:var(--ac2)}
.pn{display:flex;justify-content:space-between;gap:12px;margin-top:30px;flex-wrap:wrap}
footer{border-top:1px solid var(--bd);padding:22px 20px calc(30px + env(safe-area-inset-bottom));color:var(--mu);font-size:14px;text-align:center}footer a{color:var(--mu);margin:0 8px}
.pt-wrap{overflow-x:auto;margin:20px -20px;padding:0 20px 8px}.pt{display:grid;grid-template-columns:repeat(18,minmax(52px,1fr));grid-template-rows:repeat(7,minmax(58px,auto)) 18px repeat(2,minmax(58px,auto));gap:4px;min-width:980px}
.cell{display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:10px;border:1px solid var(--bd);background:var(--card);text-decoration:none;color:var(--tx);padding:4px 2px;line-height:1.15}
.cell small{font-size:10px;color:var(--mu)}.cell b{font-size:16px}.cell span{font-size:9px;color:var(--mu);max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.cell:hover{border-color:var(--ac2);background:rgba(10,132,255,.2)}
.c-alkali{border-bottom:3px solid #5aa9ff}.c-alkaline{border-bottom:3px solid #64d2ff}.c-transition{border-bottom:3px solid #bf5af2}.c-posttransition{border-bottom:3px solid #30d158}
.c-metalloid{border-bottom:3px solid #ffd60a}.c-nonmetal{border-bottom:3px solid #ff9f0a}.c-halogen{border-bottom:3px solid #ff453a}.c-noble{border-bottom:3px solid #ff375f}
.c-lanthanide{border-bottom:3px solid #8e8ef5}.c-actinide{border-bottom:3px solid #ac8e68}
.az{columns:3 200px;list-style:none;padding:0;margin:0}.az li{margin:0 0 6px}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
""".strip()

MARK = ('<svg viewBox="0 0 200 200" aria-hidden="true" focusable="false"><g fill="none" stroke="#5aa9ff" stroke-width="14" stroke-linecap="round">'
        '<ellipse cx="100" cy="100" rx="88" ry="32"/><ellipse cx="100" cy="100" rx="88" ry="32" transform="rotate(60 100 100)"/>'
        '<ellipse cx="100" cy="100" rx="88" ry="32" transform="rotate(120 100 100)"/></g><circle cx="188" cy="100" r="15" fill="#b9dbff"/>'
        '<circle cx="100" cy="100" r="30" fill="#0a84ff"/></svg>')


def shell(title, desc, url, body, graph, rel, robots=None, absolute=False):
    """Complete static page. `rel` is the path prefix to the site root ('' or '../')."""
    p = BASE if absolute else rel
    home = p if (absolute or rel) else "./"
    head_robots = f'<meta name="robots" content="{robots}">' if robots else social_meta(title, desc, url)
    ld = jsonld({"@context": "https://schema.org", "@graph": graph}) if graph else ""
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="glass">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc, quote=True)}">
{head_robots}
<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<meta name="author" content="{AUTHOR}">
<link rel="icon" href="{p}favicon.ico" sizes="16x16 32x32 48x48">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="manifest" href="{p}manifest.webmanifest">
<style>{CSS}</style>
{ld}
</head>
<body>
<header class="top"><a class="brand" href="{home}">{MARK}<span>Quantum Atom 2.0</span></a>
<nav aria-label="Primary"><a href="{p}simulation.html">Atom Simulator</a><a href="{p}nucleus_explorer.html">Nucleus Explorer</a><a href="{p}elements.html">All elements</a></nav></header>
{body}
<footer><a href="{home}">Home</a><a href="{p}simulation.html">Atom Simulator</a><a href="{p}nucleus_explorer.html">Nucleus Explorer</a><a href="{p}elements.html">All 118 elements</a>
<p style="margin:12px 0 0">© 2026 {AUTHOR}. Quantum Atom 2.0 is free to use in the browser.</p></footer>
</body>
</html>
"""


# ----------------------------------------------------------------------------------------------
# Element pages + hub
# ----------------------------------------------------------------------------------------------
def element_pages(els):
    by_z = {e["Z"]: e for e in els}
    count = 0
    for e in els:
        z, sym, name, cat = e["Z"], e["sym"], e["name"], e["cat"]
        n_neut = max(0, e["A"] - z)
        cat_label = CATEGORY_LABEL[cat]
        alt = ALT_NAMES.get(name)
        url = f"{BASE}element/{e['slug']}.html"
        grp = e["group"]
        pos_txt = f"period {e['period']}, group {grp}" if grp else f"period {e['period']} (the {cat} series, usually drawn as a separate row below the main table)"
        title = f"{name} ({sym}) Electron Configuration & 3D Atom Model"
        desc = (f"{name} ({sym}), atomic number {z}: electron configuration {e['condensed']}; {plural(z, 'proton')}, {plural(n_neut, 'neutron')}. "
                f"See its 3D orbital cloud free in your browser.")
        shapes = ", ".join(f"{SHAPE[t]} {t}" for t in e["types"])
        extra = []
        if e["plain"]:
            extra.append(f"{name} is a known exception to the simple Madelung (aufbau) filling order: plain filling would give {e['plain']}, "
                         f"but the {'predicted' if z >= 103 else 'observed'} ground state is {e['full']}.")
        if z >= 103:
            extra.append(f"{name} is a synthetic element made in tiny amounts, so its configuration is a prediction rather than a measurement.")
        if z in RADIOACTIVE:
            extra.append(f"Every known isotope of {name} is radioactive.")
        alt_txt = f" (also spelled {alt})" if alt else ""
        blurb = (esc(f"The simulator classifies {name} as a {cat_label.lower()}, but the properties of such short-lived elements are largely predicted rather than measured.")
                 if z >= 104 else esc(CATEGORY_BLURB[cat]).capitalize() + ".")

        faqs = [
            (f"What is the electron configuration of {name}?",
             f"The ground-state electron configuration of {name} ({sym}) is {e['full']}, written {e['condensed']} in noble-gas shorthand. " + " ".join(x for x in extra[:1] if e["plain"])),
            (f"How many protons, neutrons and electrons does {name} have?",
             f"A neutral {name} atom has {plural(z, 'proton')} and {plural(z, 'electron')}. The isotope used in the simulator, {sym}-{e['A']}, has {plural(n_neut, 'neutron')}."),
            (f"Where is {name} in the periodic table?",
             f"{name} ({sym}) is element {z}, in {pos_txt}. Its category is {cat_label.lower()}."),
            (f"Can I see the orbitals of {name} in 3D?",
             f"Yes. Quantum Atom 2.0 draws {name} as a rotatable 3D probability cloud, free in the browser with nothing to install."),
        ]
        faqs = [(q, a.strip()) for q, a in faqs]

        # related links
        rel_items = []
        seen = {z}

        def add(el, label=None):
            if el["Z"] not in seen:
                seen.add(el["Z"])
                rel_items.append(f'<li><a href="{el["slug"]}.html">{esc(el["name"])} ({el["sym"]})</a></li>')
        if grp:
            for o in els:
                if o["group"] == grp:
                    add(o)
        near = sorted((o for o in els if o["cat"] == cat), key=lambda o: abs(o["Z"] - z))
        for o in near[:7]:
            add(o)

        prev_e, next_e = by_z.get(z - 1), by_z.get(z + 1)
        pn = '<div class="pn">'
        pn += (f'<a href="{prev_e["slug"]}.html">← {esc(prev_e["name"])} ({prev_e["sym"]})</a>' if prev_e else "<span></span>")
        pn += (f'<a href="{next_e["slug"]}.html">{esc(next_e["name"])} ({next_e["sym"]}) →</a>' if next_e else "<span></span>")
        pn += "</div>"

        shell_items = "".join(f'<li>n={n}: <b>{c}</b></li>' for n, c in sorted(e["shells"].items()))
        facts = [("Atomic number", z), ("Symbol", sym), ("Category", cat_label), ("Position", f"Period {e['period']}" + (f", group {grp}" if grp else "")),
                 ("Atomic mass", f"{e['mass']} u"), ("Isotope shown", f"{sym}-{e['A']}"), ("Protons", z), ("Neutrons", n_neut), ("Electrons (neutral)", z)]
        facts_html = "".join(f'<div class="glass"><dt>{k}</dt><dd>{esc(str(v))}</dd></div>' for k, v in facts)
        faq_html = "".join(f'<details class="glass"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
        notes = "".join(f"<p>{esc(x)}</p>" for x in extra)

        body = f"""<main>
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../">Home</a></li><li><a href="../elements.html">Elements</a></li><li aria-current="page">{esc(name)}</li></ol></nav>
<h1>{esc(name)} ({sym}) <span>electron configuration &amp; 3D atom model</span></h1>
<p class="lede">{esc(name)}{alt_txt} is element {z}, a {esc(cat_label.lower())} in {esc(pos_txt)}. Its ground-state electron configuration is {esc(e['full'])}. Explore its orbital-shaped probability cloud in the free Quantum Atom 2.0 simulator.</p>
<div class="btns"><a class="btn" href="../simulation.html#el={sym}">Open {esc(name)} in the 3D simulator</a><a class="btn alt" href="../nucleus_explorer.html#el={sym}">Explore the {esc(name)} nucleus</a></div>
<h2>{esc(name)} at a glance</h2>
<dl class="facts">{facts_html}</dl>
<h2>Electron configuration of {esc(name)}</h2>
<p class="glass cfg">{esc(e['full'])}</p>
<p>In noble-gas shorthand: <b>{esc(e['condensed'])}</b>. Electrons per shell:</p>
<ul class="shells">{shell_items}</ul>
{notes}
<h2>The orbitals of {esc(name)}</h2>
<p>{esc(name)} has electrons in {esc(shapes)} orbitals, out to shell n={e['nmax']}. Quantum mechanics does not give electrons orbits. Each orbital is a cloud of probability: denser where the electron is more likely to be found. The simulator draws these clouds as points of light so their true shape is visible, and you can rotate them in 3D. {blurb}</p>
<h2>Questions about {esc(name)}</h2>
{faq_html}
<h2>Related elements</h2>
<ul class="rel">{''.join(rel_items)}</ul>
{pn}
</main>"""
        graph = [
            person(),
            {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "en",
             "isPartOf": {"@id": BASE + "#website"}, "author": {"@id": BASE + "#author"}, "dateModified": LASTMOD,
             "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMAGE},
             "about": {"@type": "Thing", "name": name, "alternateName": [sym] + ([alt] if alt else []),
                       "description": f"Chemical element {z} ({sym}), {cat_label.lower()}."},
             "breadcrumb": {"@id": url + "#breadcrumb"}},
            {**breadcrumb([("Home", BASE), ("Elements", BASE + "elements.html"), (name, url)]), "@id": url + "#breadcrumb"},
            {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        ]
        (ROOT / "element" / f"{e['slug']}.html").write_text(shell(title, desc, url, body, graph, "../"), encoding="utf-8")
        count += 1
    return count


def hub_page(els):
    def pos(e):
        z = e["Z"]
        if 57 <= z <= 71: return 9, z - 57 + 3
        if 89 <= z <= 103: return 10, z - 89 + 3
        return e["period"], e["group"]
    cells = ""
    for e in els:
        r, c = pos(e)
        cells += (f'<a class="cell c-{e["cat"]}" style="grid-row:{r};grid-column:{c}" href="element/{e["slug"]}.html" '
                  f'title="{esc(e["name"])}, atomic number {e["Z"]}"><small>{e["Z"]}</small><b>{e["sym"]}</b><span>{esc(e["name"])}</span></a>')
    az = "".join(f'<li><a href="element/{e["slug"]}.html">{esc(e["name"])} ({e["sym"]})</a> <span style="color:var(--mu)">· {e["Z"]}</span></li>'
                 for e in sorted(els, key=lambda x: x["name"]))
    url = BASE + "elements.html"
    title = "Periodic Table: All 118 Elements in 3D | Quantum Atom 2.0"
    desc = ("Every chemical element from hydrogen to oganesson, each with its electron configuration and a free interactive 3D orbital model. "
            "Pick an element to explore it.")
    body = f"""<main class="wide">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="./">Home</a></li><li aria-current="page">Elements</li></ol></nav>
<h1>Periodic table of all 118 elements <span>electron configurations &amp; 3D atom models</span></h1>
<p class="lede">Choose any element, from hydrogen to oganesson, to see its electron configuration, its protons, neutrons and electrons, and a link to its rotatable 3D orbital cloud in the Quantum Atom 2.0 simulator.</p>
<div class="btns"><a class="btn" href="simulation.html">Open the 3D simulator</a><a class="btn alt" href="nucleus_explorer.html">Nucleus Explorer</a></div>
<div class="pt-wrap"><div class="pt" role="group" aria-label="Periodic table">{cells}</div></div>
<h2>Elements A to Z</h2>
<ul class="az">{az}</ul>
</main>"""
    graph = [
        person(),
        {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": SITE, "inLanguage": "en", "publisher": {"@id": BASE + "#author"}},
        {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "en",
         "isPartOf": {"@id": BASE + "#website"}, "dateModified": LASTMOD, "breadcrumb": {"@id": url + "#breadcrumb"},
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(els), "itemListElement": [
             {"@type": "ListItem", "position": e["Z"], "name": f"{e['name']} ({e['sym']})", "url": f"{BASE}element/{e['slug']}.html"} for e in els]}},
        {**breadcrumb([("Home", BASE), ("Elements", url)]), "@id": url + "#breadcrumb"},
    ]
    (ROOT / "elements.html").write_text(shell(title, desc, url, body, graph, ""), encoding="utf-8")


def not_found():
    body = f"""<main style="text-align:center;padding-top:80px"><h1>Page not found</h1>
<p class="lede">That page does not exist, but every element does.</p>
<div class="btns" style="justify-content:center"><a class="btn" href="{BASE}">Quantum Atom 2.0 home</a><a class="btn alt" href="{BASE}elements.html">Browse all 118 elements</a></div></main>"""
    (ROOT / "404.html").write_text(shell("Page not found | Quantum Atom 2.0", "Page not found.", BASE + "404.html", body, None, "", robots="noindex,follow", absolute=True), encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# Inject SEO into the three existing application pages
# ----------------------------------------------------------------------------------------------
def strip_block(src, key):
    return re.sub(rf"\n?<!-- {key}:start -->.*?<!-- {key}:end -->\n?", "\n", src, flags=re.S)


def wrap(key, content):
    return f"<!-- {key}:start -->\n{content}\n<!-- {key}:end -->\n"


def faq_from_dom(src):
    out = []
    for q, a in re.findall(r"<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>", src, flags=re.S):
        clean = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
        out.append((clean(q), clean(a)))
    return out


FEATURES = {
    "index.html": ["All 118 elements, hydrogen to oganesson", "True orbital-shaped probability clouds", "Nucleus Explorer from atom to quarks",
                   "Photon and entanglement modes", "Shareable links to any element", "Runs in the browser on phones and computers"],
    "simulation.html": ["All 118 elements, hydrogen to oganesson", "Orbital-shaped 3D probability clouds", "Electron configurations and excited states",
                        "Photon mode", "4D spacetime view", "Shareable links to any element (#el=Fe)"],
    "nucleus_explorer.html": ["Proton and neutron clouds", "Zoom from the atom down to quark structure", "Scale down to the Planck length",
                              "Antimatter mode", "Shareable links to any element"],
}

FALLBACK = {
    "simulation.html": ("Quantum Atom 2.0 — 3D Atom Simulator for All 118 Elements",
        ["Quantum Atom 2.0 is a free, real-time 3D atom simulator that runs in your browser. Choose any element from hydrogen to oganesson and rotate its electron cloud, drawn in the true shape of each orbital: spheres for s, dumbbells for p, lobes for d and f.",
         "Switch between modes to see excited states, photons and a 4D spacetime view, read each element's electron configuration, and share a link to a specific element by adding #el= and its symbol to the address, for example simulation.html#el=Fe for iron.",
         "The simulator needs JavaScript and a WebGL-capable browser."]),
    "nucleus_explorer.html": ("Quantum Atom 2.0 — Nucleus Explorer: Protons, Neutrons and Quarks in 3D",
        ["The Nucleus Explorer is a free interactive 3D view of the atomic nucleus. Pick any element, then zoom in through the proton and neutron clouds to the quarks inside them, and on down the scale to the Planck length.",
         "An antimatter mode relabels protons and neutrons as antiprotons and antineutrons. Share a link to a specific element by adding #el= and its symbol to the address, for example nucleus_explorer.html#el=Fe.",
         "The Nucleus Explorer needs JavaScript and a WebGL-capable browser."]),
}

SR_CSS = (".qa-seo-only{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;"
          "clip:rect(0,0,0,0);clip-path:inset(50%);white-space:nowrap;border:0}")


def inject_pages():
    for fname, meta in PAGES.items():
        path = ROOT / fname
        src = path.read_text(encoding="utf-8")
        for key in ("seo", "seo-icons", "seo-body"):
            src = strip_block(src, key)
        url, title, desc = meta["url"], meta["title"], meta["desc"]
        src = re.sub(r"<title>.*?</title>", lambda m: f"<title>{esc(title)}</title>", src, count=1, flags=re.S)
        desc_tag = f'<meta name="description" content="{esc(desc, quote=True)}">'
        if re.search(r'<meta name="description"', src):
            src = re.sub(r'<meta name="description" content="[^"]*">', lambda m: desc_tag, src, count=1)
        else:
            src = src.replace("</title>", "</title>\n" + desc_tag, 1)
        if '<meta name="author"' not in src:
            src = src.replace(desc_tag, desc_tag + f'\n<meta name="author" content="{AUTHOR}">', 1)

        graph = [person()]
        if fname == "index.html":
            graph.append({"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": SITE, "inLanguage": "en", "publisher": {"@id": BASE + "#author"}})
            graph.append(web_app(BASE, SITE, desc, FEATURES[fname]))
            graph.append({"@type": "WebPage", "@id": BASE + "#webpage", "url": BASE, "name": title, "description": desc, "inLanguage": "en",
                          "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": BASE + "#app"}, "dateModified": LASTMOD,
                          "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMAGE}})
            faqs = faq_from_dom(src)
            if faqs:
                graph.append({"@type": "FAQPage", "@id": BASE + "#faq", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
        else:
            label = "Atom Simulator" if fname == "simulation.html" else "Nucleus Explorer"
            graph.append({"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": SITE, "inLanguage": "en", "publisher": {"@id": BASE + "#author"}})
            graph.append(web_app(url, f"{SITE} {label}", desc, FEATURES[fname]))
            graph.append({"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en",
                          "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": url + "#app"}, "dateModified": LASTMOD,
                          "breadcrumb": {"@id": url + "#breadcrumb"}})
            graph.append({**breadcrumb([("Home", BASE), (label, url)]), "@id": url + "#breadcrumb"})

        block = "\n".join([social_meta(title, desc, url), '<link rel="preconnect" href="https://cdnjs.cloudflare.com">',
                           jsonld({"@context": "https://schema.org", "@graph": graph})])
        if fname != "index.html":
            block += f"\n<style>{SR_CSS}</style>"
        anchor = desc_tag
        i = src.index(anchor) + len(anchor)
        # keep the author meta (if we just added it) directly after description
        m = re.match(r'\n<meta name="author"[^>]*>', src[i:])
        if m:
            i += m.end()
        src = src[:i] + "\n" + wrap("seo", block) + src[i:]

        # Crawlable icon links go AFTER the existing themed data-URI favicon, which the theme script edits by selector.
        icons = (f'<link rel="icon" href="favicon.ico" sizes="16x16 32x32 48x48">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
                 f'<link rel="manifest" href="manifest.webmanifest">')
        src = src.replace("</head>", wrap("seo-icons", icons) + "</head>", 1)

        # Headings: add a space before <br> so text extraction reads "dots on", not "dotson". Rendering is unchanged.
        src = re.sub(r"<h([1-3])\b[^>]*>.*?</h\1>", lambda m: re.sub(r"(?<=\S)<br\s*/?>", " <br>", m.group(0)), src, flags=re.S)

        if fname == "index.html":
            src = src.replace('<a href="https://nazat02.github.io/Quantum-Atom/index_dark.html">Classic edition ↗</a></div> </footer>',
                              '<a href="elements.html">All elements</a><a href="https://nazat02.github.io/Quantum-Atom/index_dark.html">Classic edition ↗</a></div> </footer>', 1)
            marker = "Thirteen of them are named after scientists from the section above.</p>"
            link = (' <a href="elements.html" style="color:var(--cx2,#5aa9ff);text-decoration:underline;text-underline-offset:3px">'
                    'Browse the A to Z index of all 118 elements →</a>')
            if marker in src and "Browse the A to Z index" not in src:
                src = src.replace(marker, marker[:-4] + link + "</p>", 1)
        else:
            h1, paras = FALLBACK[fname]
            body = (f'<section class="qa-seo-only" aria-labelledby="qa-seo-h1"><h1 id="qa-seo-h1">{esc(h1)}</h1>'
                    + "".join(f"<p>{esc(p)}</p>" for p in paras)
                    + '<p><a href="elements.html">Browse all 118 elements</a> · <a href="./">Quantum Atom 2.0 home</a> · '
                      '<a href="simulation.html">Atom Simulator</a> · <a href="nucleus_explorer.html">Nucleus Explorer</a></p></section>'
                      f'\n<noscript><div style="position:fixed;inset:0;background:#000;color:#f5f5f7;font:16px/1.6 system-ui,sans-serif;padding:32px;z-index:99999;overflow:auto">'
                      f'<p style="font-size:24px;font-weight:700">{esc(h1)}</p><p>{esc(paras[0])}</p><p>Please enable JavaScript to use it. Meanwhile, '
                      f'<a style="color:#5aa9ff" href="elements.html">browse all 118 elements</a>.</p></div></noscript>')
            j = src.rindex("</body>")
            src = src[:j] + wrap("seo-body", body) + src[j:]
        path.write_text(src, encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# Crawl files + assets
# ----------------------------------------------------------------------------------------------
def crawl_files(els):
    urls = [BASE, BASE + "simulation.html", BASE + "nucleus_explorer.html", BASE + "elements.html"] + [f"{BASE}element/{e['slug']}.html" for e in els]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{u}</loc><lastmod>{LASTMOD}</lastmod></url>" for u in urls]
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    manifest = {"name": SITE, "short_name": "Quantum Atom", "description": PAGES["index.html"]["desc"], "lang": "en",
                "start_url": "./", "scope": "./", "display": "standalone", "orientation": "any",
                "background_color": "#000000", "theme_color": "#000000", "categories": ["education", "science"],
                "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
                          {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                          {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "manifest.webmanifest").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def assets():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow not installed: skipping image assets (existing ones are kept).")
        return
    import math

    def mark(size, bg=None, scale=1.0, ss=4):
        S = size * ss
        im = Image.new("RGBA", (S, S), bg or (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        k = S / 200 * scale
        off = S * (1 - scale) / 2
        P = lambda x, y: (off + x * k, off + y * k)
        for ang in (0, 60, 120):
            pts = []
            for i in range(361):
                t = math.radians(i)
                x, y = 88 * math.cos(t), 32 * math.sin(t)
                a = math.radians(ang)
                pts.append(P(100 + x * math.cos(a) - y * math.sin(a), 100 + x * math.sin(a) + y * math.cos(a)))
            r = max(1.0, 7 * k)  # stamp discs along the path: smooth stroke, no joint artefacts
            for (px, py) in pts:
                d.ellipse((px - r, py - r, px + r, py + r), fill=(90, 169, 255, 255))
        for (cx, cy, r, col) in ((188, 100, 15, (185, 219, 255, 255)), (100, 100, 30, (10, 132, 255, 255))):
            x, y = P(cx, cy)
            d.ellipse((x - r * k, y - r * k, x + r * k, y + r * k), fill=col)
        return im.resize((size, size), Image.LANCZOS)

    black = (0, 0, 0, 255)
    mark(180, black, 0.78).convert("RGB").save(ROOT / "apple-touch-icon.png", optimize=True)
    mark(192, black, 0.82).convert("RGB").save(ROOT / "icon-192.png", optimize=True)
    mark(512, black, 0.82).convert("RGB").save(ROOT / "icon-512.png", optimize=True)
    mark(512, black, 0.6).convert("RGB").save(ROOT / "icon-maskable-512.png", optimize=True)  # inside the 80% safe zone
    mark(256).save(ROOT / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])

    def font(sz, bold=True):
        for p in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf" if bold else "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
            if Path(p).exists():
                return ImageFont.truetype(p, sz)
        return ImageFont.load_default()

    W, H = 1200, 630
    og = Image.new("RGB", (W, H), (0, 0, 0))
    og.paste(mark(460, (0, 0, 0, 255), 0.86), (710, 85))
    d = ImageDraw.Draw(og)
    d.text((80, 200), "Quantum Atom 2.0", font=font(66), fill=(245, 245, 247))
    d.text((80, 300), "Free 3D atom simulator", font=font(40, False), fill=(185, 219, 255))
    d.text((80, 355), "All 118 elements · Nucleus explorer", font=font(32, False), fill=(161, 161, 166))
    d.rounded_rectangle((80, 450, 380, 510), radius=18, fill=(10, 132, 255))
    d.text((112, 462), "Rotate an atom", font=font(30), fill=(255, 255, 255))
    og.save(ROOT / "og-image.png", optimize=True)


def main():
    els = load_elements()
    (ROOT / "element").mkdir(exist_ok=True)
    n = element_pages(els)
    hub_page(els)
    not_found()
    inject_pages()
    crawl_files(els)
    assets()
    print(f"OK: {n} element pages, hub, 404, sitemap ({n + 4} URLs), robots, manifest, assets. Base: {BASE}  lastmod: {LASTMOD}")


if __name__ == "__main__":
    sys.exit(main())
