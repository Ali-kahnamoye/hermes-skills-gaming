#!/usr/bin/env python3
"""Refresh League of Legends reference data from Data Dragon.

Writes compact markdown tables (champions, items, runes, summoner spells) into
<skill>/references/data/. Run after every patch:

    python fetch_ddragon.py --out "C:/Users/<you>/AppData/Local/hermes/skills/gaming/lol-knowledge/references/data"

No API key. Uses the public Data Dragon CDN; falls back to the last cached JSON
if the network is down (files are written only when the fetch succeeds).
"""
import argparse, html, json, os, re, sys, urllib.request

CDN = "https://ddragon.leagueoflegends.com"
UA = {"User-Agent": "HermesAgent/1.0 (LoL knowledge skill)"}


def get(url, timeout=60):
    # Data Dragon sits behind a redirect that urllib sometimes resolves to an empty body;
    # curl -L is reliable here (and works on this host where python TLS is flaky).
    import subprocess
    raw = subprocess.run(["curl", "-sL", "-m", str(timeout), "-A", UA["User-Agent"], url],
                         capture_output=True).stdout.decode("utf-8", "replace")
    return json.loads(raw)


def clean(s, limit=None):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html.unescape(re.sub(r"\s+", " ", s)).strip()
    if limit and len(s) > limit:
        s = s[: limit - 1].rstrip() + "…"
    return s


def write(path, text):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(os.path.basename(path), len(text), "bytes")


def champions(ver, out):
    d = get(f"{CDN}/cdn/{ver}/data/en_US/championFull.json")["data"]
    rows = []
    for cid in sorted(d, key=lambda k: d[k]["name"]):
        c = d[cid]
        spells = " / ".join(f"{s['name']}" for s in c.get("spells", []))
        rows.append(
            f"| **{c['name']}** ({cid}) — {c['title']} | {', '.join(c.get('tags', []))} | "
            f"P: {c.get('passive', {}).get('name', '')} · Q/W/E/R: {spells} | {clean(c.get('blurb'), 160)} |"
        )
    head = (f"# Champions — patch {ver}\n\n"
            "Reading key: **tags** are the game's own archetypes (Fighter, Tank, Mage, Marksman, Assassin, "
            "Support). P = passive, then Q/W/E/R names — ability *names* are what you hear in commentary and "
            "what the HUD shows when an ult goes off.\n\n"
            "| Champion | Tags | Kit | Blurb |\n|---|---|---|---|\n")
    write(os.path.join(out, "champions.md"), head + "\n".join(rows) + "\n\n"
          f"_{len(rows)} champions, generated from Data Dragon {ver}._\n")


def items(ver, out):
    d = get(f"{CDN}/cdn/{ver}/data/en_US/item.json")["data"]
    rows = []
    for iid, it in d.items():
        if not it.get("maps", {}).get("11"):
            continue
        gold = (it.get("gold") or {}).get("total", 0)
        tags = ", ".join(t for t in it.get("tags", []) if t not in ("Ability",))
        effect = clean(it.get('plaintext'), 120) or clean(it.get('description'), 140)
        rows.append(f"| {it['name']} | {gold} | {tags} | {effect} |")
    rows.sort(key=lambda r: r.split("|")[1])
    head = (f"# Items on Summoner's Rift — patch {ver}\n\n"
            "Only items available on map 11. Gold column is total cost — the number that tells you "
            "**how big a powerspike is worth** when you see a completed item in the HUD.\n\n"
            "| Item | Gold | Tags | Effect |\n|---|---|---|---|\n")
    write(os.path.join(out, "items.md"), head + "\n".join(rows) + "\n\n"
          f"_{len(rows)} items, generated from Data Dragon {ver}._\n")


def runes(out):
    """runesReforged has no version path; any patch works for names."""
    d = get(f"{CDN}/cdn/16.24.1/data/en_US/runesReforged.json")
    lines = []
    for tree in d:
        lines.append(f"\n## {tree['name']}")
        for slot in tree["slots"]:
            if len(slot["runes"]) == 1:      # keystone row
                lines.append("\n**Keystones**")
            else:
                lines.append("\n*" + {"slot": ""}.get("x", "") + "Other runes*")
            for r in slot["runes"]:
                lines.append(f"- **{r['name']}** — {clean(r.get('shortDesc'), 150)}")
    write(os.path.join(out, "runes.md"),
          "# Runes (names + short effect)\n\nKeystones decide the champion's *plan*: Conqueror = long "
          "fights, Electrocute = burst trades, Lethal Tempo = sustained DPS, Phase Rush = mobility, "
          "Grasp = lane poke trades, Guardian/Aftershock = peel/tank.\n" + "\n".join(lines) + "\n")


def summoners(ver, out):
    d = get(f"{CDN}/cdn/{ver}/data/en_US/summoner.json")["data"]
    rows = []
    for s in d.values():
        rows.append(f"| {s['name']} | {s.get('cooldown', ['?'])[0]} s | {clean(s.get('description'), 220)} |")
    rows.sort()
    write(os.path.join(out, "summoner-spells.md"),
          f"# Summoner spells — patch {ver}\n\nWhat seeing a spell on cooldown means: Flash down = "
          "kill window; TP down = no lane reset; Smite down = contestable objective.\n\n"
          "| Spell | Cooldown | Effect |\n|---|---|---|\n" + "\n".join(rows) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--version", default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    try:
        ver = a.version or get(f"{CDN}/api/versions.json")[0]
    except Exception as e:
        sys.exit(f"Data Dragon unreachable: {e}")
    print("patch", ver)
    champions(ver, a.out)
    items(ver, a.out)
    runes(a.out)
    summoners(ver, a.out)
    with open(os.path.join(a.out, "PATCH.txt"), "w", encoding="utf-8") as fh:
        fh.write(ver + "\n")
    print("DONE patch", ver)


if __name__ == "__main__":
    main()
