# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Build the inventory documents and the glossary from their YAML sources.

    uv run tools/build_inventory.py           write the generated files listed below
    uv run tools/build_inventory.py --check   exit 1 if any generated file is missing or stale

Sources and what they generate:
    research/systems/*.yaml + research/institutions.yaml  ->  research/inventory.{sr,en}.md
    research/unofficial/*.yaml                            ->  research/inventory-unofficial.{sr,en}.md
    glossary.yaml                                         ->  glossary.md
Schemas: research/systems/README.md, research/unofficial/README.md. Never edit generated files by hand.
"""
import argparse
import glob
import os
import sys
import unicodedata
from urllib.parse import urlparse

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cyr2lat import to_latin  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ("sr", "en")
TIERS = (1, 2, 3, "out")

T = {
    "sr": {
        "title": "Инвентар државног софтвера Србије",
        "generated": "Генерисано из `research/systems/*.yaml` и `research/institutions.yaml` "
        "помоћу `tools/build_inventory.py`. Не мењати ручно: измене уносити у YAML и покренути `make`.",
        "other": "English version: [inventory.en.md](inventory.en.md). Изазови и налази за предлог: "
        "[challenges.sr.md](challenges.sr.md).",
        "legend": "⚠ означава податак који је само делимично потврђен.",
        "counts": "Број ставки: {total} (ниво 1: {t1}, ниво 2: {t2}, ниво 3: {t3}, ван обухвата: {out}).",
        "as_of": "Стање на дан {date}.",
        "tiers": {
            1: ("Ниво 1: заједничке платформе и инфраструктура",
                "Очигледно језгро нове службе; већина је већ у надлежности ИТЕ."),
            2: ("Ниво 2: секторски системи",
                "Данас их воде министарства. Служба би их градила и одржавала, а министарства би задржала "
                "надлежност над политиком."),
            3: ("Ниво 3: опрезно (правосуђе, избори, независни надзор)",
                "Устав и преговори са ЕУ (поглавље 23) траже да ове институције контролишу своје системе. "
                "Служба може понудити хостинг, заједничке компоненте и инжењере по споразуму, али не и власништво."),
            "out": ("Ван обухвата: независна тела и државна предузећа", ""),
        },
        "cols": ["Систем", "Власник данас", "Шта ради", "Изградио / одржава", "Стање", "Извори"],
        "cols_out": ["Систем", "Власник", "Зашто остаје ван", "Извори"],
        "vendors": "Добављачи који се понављају",
        "vendors_note": "Добављачи наведени код најмање два система. ⚠ значи да веза није потврђена.",
        "vendors_cols": ["Добављач", "Системи"],
        "abbr": "Скраћенице",
        "abbr_cols": ["Скраћеница", "Назив"],
    },
    "en": {
        "title": "Inventory of Serbian state software",
        "generated": "Generated from `research/systems/*.yaml` and `research/institutions.yaml` "
        "by `tools/build_inventory.py`. Do not edit by hand: change the YAML and run `make`.",
        "other": "Serbian version: [inventory.sr.md](inventory.sr.md). Challenges and findings for the "
        "proposal (Serbian): [challenges.sr.md](challenges.sr.md).",
        "legend": "⚠ marks information that is only partly confirmed.",
        "counts": "Entries: {total} (tier 1: {t1}, tier 2: {t2}, tier 3: {t3}, out of scope: {out}).",
        "as_of": "Status as of {date}.",
        "tiers": {
            1: ("Tier 1: shared platforms and infrastructure",
                "The obvious core of the department; most already sit with ITE."),
            2: ("Tier 2: sector systems",
                "Ministries run them today. The department would build and run them, and the ministries "
                "would keep policy ownership."),
            3: ("Tier 3: handle with care (judiciary, elections, independent oversight)",
                "The Constitution and EU accession (Chapter 23) need these institutions to control their own "
                "systems. Offer hosting, shared components and engineers under service agreements, not ownership."),
            "out": ("Out of scope: independent bodies and state-owned companies", ""),
        },
        "cols": ["System", "Owner today", "What it does", "Built / run by", "Status", "Sources"],
        "cols_out": ["System", "Owner", "Why it stays out", "Sources"],
        "vendors": "Vendors that recur",
        "vendors_note": "Vendors named for at least two systems. ⚠ means the link is not confirmed.",
        "vendors_cols": ["Vendor", "Systems"],
        "abbr": "Abbreviations",
        "abbr_cols": ["Abbreviation", "Name"],
    },
}


# ---------------------------------------------------------------- loading and checks


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        try:
            return yaml.safe_load(f)
        except yaml.YAMLError as e:
            sys.exit(
                f"{os.path.relpath(path, ROOT)}: invalid YAML\n{e}\n"
                "Hint: a plain value cannot contain ': ' or ' #'. Run tools/fix_yaml_quotes.py on the file."
            )


def load():
    institutions = load_yaml(os.path.join(ROOT, "research", "institutions.yaml"))
    sectors = []
    for path in sorted(glob.glob(os.path.join(ROOT, "research", "systems", "*.yaml"))):
        data = load_yaml(path)
        data["_path"] = os.path.relpath(path, ROOT)
        sectors.append(data)
    return institutions, sectors


def validate(institutions, sectors):
    errors, seen = [], {}
    for sec in sectors:
        where = sec["_path"]
        if sec.get("tier") not in TIERS:
            errors.append(f"{where}: tier must be one of {TIERS}")
        for key in ("order", "sector"):
            if key not in sec:
                errors.append(f"{where}: missing {key}")
        for s in sec.get("systems") or []:
            sid = s.get("id", "?")
            at = f"{where}: {sid}"
            if sid in seen:
                errors.append(f"{at}: duplicate id (also in {seen[sid]})")
            seen[sid] = where
            fields = ["name", "does"] + (["note"] if sec.get("tier") == "out" else ["built_by", "status"])
            for field in fields:
                value = s.get(field)
                if not isinstance(value, dict) or not all(isinstance(value.get(l), str) and value[l] for l in LANGS):
                    errors.append(f"{at}: {field} needs non-empty sr and en strings")
            for owner in s.get("owners") or []:
                if owner not in institutions:
                    errors.append(f"{at}: unknown owner {owner!r} (add it to research/institutions.yaml)")
            if not s.get("owners"):
                errors.append(f"{at}: owners is empty")
            if not s.get("sources"):
                errors.append(f"{at}: sources is empty")
            if s.get("confidence", "confirmed") not in ("confirmed", "partial"):
                errors.append(f"{at}: confidence must be confirmed or partial")
    return errors


# ---------------------------------------------------------------- markdown helpers


def width(s):
    # Same rule as the repo owner's table formatter, so generated tables stay stable under it.
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def table(header, rows):
    grid = [[cell(c) for c in header]] + [[cell(c) for c in r] for r in rows]
    widths = [max([3] + [width(r[i]) for r in grid]) for i in range(len(header))]
    line = lambda r: "| " + " | ".join(c + " " * (widths[i] - width(c)) for i, c in enumerate(r)) + " |"
    sep = "|" + "|".join("-" * (w + 2) for w in widths) + "|"
    return "\n".join([line(grid[0]), sep] + [line(r) for r in grid[1:]])


def source_link(src):
    if src.startswith(("http://", "https://")):
        host = urlparse(src).netloc.removeprefix("www.")
        return f"[{host}]({src})"
    return f"`{src}`"


def owner_names(s, institutions, lang):
    names = []
    for oid in s["owners"]:
        inst = institutions[oid]
        names.append(inst.get(f"{lang}_short") or inst[lang])
    text = " + ".join(names)
    if s.get("owner_note"):
        text += f" ({s['owner_note'][lang]})"
    return text


def system_name(s, lang):
    name = s["name"][lang]
    if s.get("confidence") == "partial":
        name += " ⚠"
    if s.get("url"):
        host = urlparse(s["url"]).netloc.removeprefix("www.") + urlparse(s["url"]).path.rstrip("/")
        name += f" ([{host}]({s['url']}))"
    return name


# ---------------------------------------------------------------- documents


def build_inventory(institutions, sectors, lang):
    t = T[lang]
    by_tier = {tier: [s for s in sectors if s["tier"] == tier] for tier in TIERS}
    count = {tier: sum(len(s["systems"]) for s in secs) for tier, secs in by_tier.items()}
    out = [
        f"# {t['title']}",
        "",
        f"> {t['generated']}",
        "",
        t["other"],
        "",
        t["legend"],
        "",
        t["counts"].format(total=sum(count.values()), t1=count[1], t2=count[2], t3=count[3], out=count["out"]),
    ]
    used_owners = set()
    for tier in TIERS:
        title, intro = t["tiers"][tier]
        out += ["", f"## {title}"]
        if intro:
            out += ["", intro]
        for sec in sorted(by_tier[tier], key=lambda s: s["order"]):
            out.append("")
            if len(by_tier[tier]) > 1:  # a tier with one sector needs no second heading
                out += [f"### {sec['sector'][lang]}", ""]
            if sec.get("note"):
                out += [sec["note"][lang], ""]
            if sec.get("as_of"):
                out += [t["as_of"].format(date=sec["as_of"]), ""]
            rows = []
            for s in sec["systems"]:
                used_owners.update(s["owners"])
                sources = ", ".join(source_link(x) for x in s["sources"])
                if tier == "out":
                    rows.append([system_name(s, lang), owner_names(s, institutions, lang), s["note"][lang], sources])
                else:
                    rows.append([
                        system_name(s, lang),
                        owner_names(s, institutions, lang),
                        s["does"][lang],
                        s["built_by"][lang],
                        s["status"][lang],
                        sources,
                    ])
            out.append(table(t["cols_out"] if tier == "out" else t["cols"], rows))

    vendors = {}
    for sec in sectors:
        for s in sec["systems"]:
            for v in s.get("vendors") or []:
                vendors.setdefault(v, []).append(s["name"][lang])
            for v in s.get("vendors_unconfirmed") or []:
                vendors.setdefault(v, []).append(s["name"][lang] + " ⚠")
    recurring = sorted(((v, names) for v, names in vendors.items() if len(names) > 1), key=lambda x: (-len(x[1]), x[0]))
    out += ["", f"## {t['vendors']}", "", t["vendors_note"], "", table(t["vendors_cols"], [[v, "; ".join(n)] for v, n in recurring])]

    abbr = sorted(
        (institutions[o][f"{lang}_short"], institutions[o][lang]) for o in used_owners if institutions[o].get(f"{lang}_short")
    )
    out += ["", f"## {t['abbr']}", "", table(t["abbr_cols"], abbr), ""]
    return "\n".join(out)


# ---------------------------------------------------------------- unofficial inventory

U = {
    "sr": {
        "title": "Незванични пројекти: шта граде грађани, удружења и партнери",
        "generated": "Генерисано из `research/unofficial/*.yaml` помоћу `tools/build_inventory.py`. Не мењати ручно: "
        "измене уносити у YAML и покренути `make`.",
        "other": "English version: [inventory-unofficial.en.md](inventory-unofficial.en.md). Званични системи: "
        "[inventory.sr.md](inventory.sr.md).",
        "intro": "Пројекти које не води држава, а који попуњавају празнине у државним услугама, надгледају их или се "
        "ослањају на њих. Колона „Веза са државом” показује на који званични систем из инвентара се односе.",
        "legend": "⚠ означава податак који је само делимично потврђен.",
        "counts": "Број ставки: {total}. Неке ставке обухватају више сродних пројеката.",
        "as_of": "Стање на дан {date}.",
        "cols": ["Пројекат", "Ко га прави", "Шта ради", "Веза са државом", "Отворени код", "Стање", "Извори"],
        "by_system": "Државни системи и незванични пројекти уз њих",
        "by_system_note": "Званични системи из инвентара уз које су грађани, заједнице или компаније направили нешто "
        "своје, и програми донатора и партнера који их развијају. Много пројеката уз исти систем указује на празнину "
        "у званичној услузи.",
        "by_system_cols": ["Државни систем", "Пројекти грађана, заједница и компанија", "Програми донатора и партнера"],
        "yes": "да",
        "no": "не",
        "unknown": "?",
        "active": {True: "Активан", False: "Неактиван", "unknown": "Непознато"},
        "funding": "Финансирање",
        "relation_bare": {
            "complements": "допуњује државне услуге",
            "alternative": "алтернатива државном решењу",
            "watchdog": "надгледа државу",
            "uses-data": "користи државне податке",
        },
        "relation": {
            "complements": "допуњује",
            "alternative": "алтернатива за",
            "watchdog": "надгледа",
            "uses-data": "користи податке из",
            "builds-capacity": "гради капацитет за",
            "precedes": "претходио државном решењу",
            "fills-gap": "попуњава празнину",
        },
        "maker_kind": {
            "individual": "појединац", "community": "заједница", "ngo": "удружење", "media": "медиј",
            "company": "компанија", "academic": "академска установа", "intl": "међународна организација",
            "movement": "покрет",
        },
    },
    "en": {
        "title": "Unofficial projects: what citizens, NGOs and partners build",
        "generated": "Generated from `research/unofficial/*.yaml` by `tools/build_inventory.py`. Do not edit by hand: "
        "change the YAML and run `make`.",
        "other": "Serbian version: [inventory-unofficial.sr.md](inventory-unofficial.sr.md). Official systems: "
        "[inventory.en.md](inventory.en.md).",
        "intro": "Projects the state does not run that fill gaps in its services, watch over them or build on them. "
        "The \"Link to the state\" column names the official system from the inventory that each one relates to.",
        "legend": "⚠ marks information that is only partly confirmed.",
        "counts": "Entries: {total}. Some entries group several related projects.",
        "as_of": "Status as of {date}.",
        "cols": ["Project", "Made by", "What it does", "Link to the state", "Open source", "Status", "Sources"],
        "by_system": "Official systems and the unofficial projects around them",
        "by_system_note": "Official systems from the inventory that citizens, communities or companies have built "
        "something of their own around, and the donor and partner programmes that develop them. Many projects around "
        "one system point to a gap in the official service.",
        "by_system_cols": ["Official system", "Citizen, community and company projects", "Donor and partner programmes"],
        "yes": "yes",
        "no": "no",
        "unknown": "?",
        "active": {True: "Active", False: "Inactive", "unknown": "Unknown"},
        "funding": "Funding",
        "relation_bare": {
            "complements": "complements state services",
            "alternative": "alternative to a state tool",
            "watchdog": "watches the state",
            "uses-data": "uses state data",
        },
        "relation": {
            "complements": "complements",
            "alternative": "alternative to",
            "watchdog": "watches",
            "uses-data": "uses data from",
            "builds-capacity": "builds capacity for",
            "precedes": "came before the state's own",
            "fills-gap": "fills a gap",
        },
        "maker_kind": {
            "individual": "individual", "community": "community", "ngo": "NGO", "media": "media",
            "company": "company", "academic": "academic", "intl": "international organisation",
            "movement": "movement",
        },
    },
}
KINDS = ("app", "platform", "database", "dataset", "library", "tool", "community", "programme", "device")


def load_unofficial():
    cats = []
    for path in sorted(glob.glob(os.path.join(ROOT, "research", "unofficial", "*.yaml"))):
        data = load_yaml(path)
        data["_path"] = os.path.relpath(path, ROOT)
        cats.append(data)
    return cats


def validate_unofficial(cats, system_ids):
    errors, seen = [], set()
    relations, makers = U["en"]["relation"], U["en"]["maker_kind"]
    for cat in cats:
        where = cat["_path"]
        for key in ("order", "category"):
            if key not in cat:
                errors.append(f"{where}: missing {key}")
        for p in cat.get("projects") or []:
            pid = p.get("id", "?")
            at = f"{where}: {pid}"
            if pid in seen or pid in system_ids:
                errors.append(f"{at}: duplicate id")
            seen.add(pid)
            for field in ("name", "does", "status"):
                value = p.get(field)
                if not isinstance(value, dict) or not all(isinstance(value.get(l), str) and value[l] for l in LANGS):
                    errors.append(f"{at}: {field} needs non-empty sr and en strings")
            for field in ("made_by",) + (("license",) if isinstance(p.get("open_source"), dict) else ()):
                value = p.get(field) if field == "made_by" else p["open_source"].get(field)
                if value is None and field == "license":
                    continue
                if not (isinstance(value, str) and value) and not (
                    isinstance(value, dict) and all(isinstance(value.get(l), str) and value[l] for l in LANGS)
                ):
                    errors.append(f"{at}: {field} must be a non-empty string or {{sr, en}}")
            if p.get("maker_kind") not in makers:
                errors.append(f"{at}: maker_kind must be one of {sorted(makers)}")
            if p.get("kind") not in KINDS:
                errors.append(f"{at}: kind must be one of {KINDS}")
            if p.get("relation") not in relations:
                errors.append(f"{at}: relation must be one of {sorted(relations)}")
            for sid in p.get("relates_to") or []:
                if sid not in system_ids:
                    errors.append(f"{at}: relates_to {sid!r} is not a system id in research/systems/")
            if p.get("active", "unknown") not in (True, False, "unknown"):
                errors.append(f"{at}: active must be true, false or unknown")
            if not p.get("sources"):
                errors.append(f"{at}: sources is empty")
    return errors


def loc(value, lang):
    """A field that is either one string for both languages or {sr, en}."""
    return value[lang] if isinstance(value, dict) else value


def open_source_cell(p, lang):
    u, oss = U[lang], p.get("open_source")
    if oss is False:
        return u["no"]
    if oss is True:
        return u["yes"]
    if isinstance(oss, dict):
        label = loc(oss["license"], lang) if oss.get("license") else u["yes"]
        return f"[{label}]({oss['repo']})" if oss.get("repo") else label
    return u["unknown"]


def build_unofficial(cats, systems_by_id, lang):
    u = U[lang]
    total = sum(len(c.get("projects") or []) for c in cats)
    out = [f"# {u['title']}", "", f"> {u['generated']}", "", u["other"], "", u["intro"], "", u["legend"], "",
           u["counts"].format(total=total)]
    counterparts = {}
    for cat in sorted(cats, key=lambda c: c["order"]):
        out += ["", f"## {cat['category'][lang]}", ""]
        if cat.get("note"):
            out += [cat["note"][lang], ""]
        if cat.get("as_of"):
            out += [u["as_of"].format(date=cat["as_of"]), ""]
        rows = []
        for p in cat.get("projects") or []:
            related = [systems_by_id[s]["name"][lang] for s in p.get("relates_to") or []]
            if related:
                link = u["relation"][p["relation"]] + ": " + ", ".join(related)
            else:
                link = u["relation_bare"].get(p["relation"], u["relation"][p["relation"]])
            for s in p.get("relates_to") or []:
                column = 1 if p["kind"] == "programme" else 0
                counterparts.setdefault(s, ([], []))[column].append(p["name"][lang])
            maker = f"{loc(p['made_by'], lang)} · {u['maker_kind'][p['maker_kind']]}"
            parts = [u["active"][p.get("active", "unknown")], p["status"][lang]]
            if p.get("funding"):
                parts.append(f"{u['funding']}: {p['funding'][lang]}")
            status = ". ".join(x.rstrip(".") for x in parts)
            rows.append([system_name(p, lang), maker, p["does"][lang], link, open_source_cell(p, lang), status,
                         ", ".join(source_link(x) for x in p["sources"])])
        out.append(table(u["cols"], rows))
    by_system = sorted(
        counterparts.items(), key=lambda kv: (-len(kv[1][0]), -len(kv[1][1]), systems_by_id[kv[0]]["name"][lang])
    )
    rows = [[systems_by_id[s]["name"][lang], "; ".join(own) or "—", "; ".join(prog) or "—"] for s, (own, prog) in by_system]
    out += ["", f"## {u['by_system']}", "", u["by_system_note"], "", table(u["by_system_cols"], rows), ""]
    return "\n".join(out)


def build_glossary(glossary):
    rows = []
    for g in glossary:
        rows.append([g["sr"], to_latin(g["sr"]), g["en"], f"`{g['code']}`" if g.get("code") else "", g.get("note", "")])
    return "\n".join([
        "# Glossary / Појмовник",
        "",
        "> Generated from `glossary.yaml` by `tools/build_inventory.py`; the Latin column is transliterated "
        "automatically. Do not edit by hand.",
        "",
        table(["Српски (ћирилица)", "Srpski (latinica)", "English", "Code", "Note"], rows),
        "",
    ])


def outputs():
    institutions, sectors = load()
    errors = validate(institutions, sectors)
    glossary = load_yaml(os.path.join(ROOT, "glossary.yaml")) or []
    for g in glossary:
        if not g.get("sr") or not g.get("en"):
            errors.append(f"glossary.yaml: entry {g!r} needs sr and en")
    systems_by_id = {s["id"]: s for sec in sectors for s in sec.get("systems") or []}
    unofficial = load_unofficial()
    errors += validate_unofficial(unofficial, systems_by_id)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(2)
    files = {}
    for lang in LANGS:
        files[os.path.join("research", f"inventory.{lang}.md")] = build_inventory(institutions, sectors, lang)
        if unofficial:
            files[os.path.join("research", f"inventory-unofficial.{lang}.md")] = build_unofficial(
                unofficial, systems_by_id, lang
            )
    files["glossary.md"] = build_glossary(glossary)
    return files


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true", help="exit 1 if a generated file is missing or stale")
    args = p.parse_args()
    stale = []
    for rel, content in outputs().items():
        path = os.path.join(ROOT, rel)
        current = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if current == content:
            continue
        if args.check:
            stale.append(rel)
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"wrote {rel}")
    if stale:
        print("stale, run `make`: " + ", ".join(stale), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
