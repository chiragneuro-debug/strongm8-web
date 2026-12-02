"""Apply legal changes. Used by the review page generator and to write the final content files.

python3 -I apply.py decisions.json "5 December 2026" [outdir]  -> writes ../../content/{terms,privacy,refunds}.html with approved changes
decisions.json: {"T1": {"status": "approved", "option": null}, ...}
"""
import html as H, json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from changes import CHANGES

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FILES = {"terms": "terms.html", "privacy": "privacy.html", "refunds": "refunds.html"}

def norm(line):
    t = re.sub(r"<[^>]+>", "", line)
    return re.sub(r"\s+", " ", H.unescape(t).replace("\xa0", " ")).strip()

def load(doc, base=None):
    return open(os.path.join(base or os.path.join(ROOT, "content"), FILES[doc])).read().split("\n")

def find(lines, start, doc, cid):
    hits = [i for i, l in enumerate(lines) if (l.strip() == start[4:] if start.startswith("raw:") else norm(l).startswith(start))]
    if len(hits) != 1:
        raise SystemExit(f"{cid}: '{start[:50]}' matches {len(hits)} lines in {doc}")
    return hits[0]

def edits_for(c, option):
    if c["options"]:
        opt = next((o for o in c["options"] if o["key"] == option), None) or next(o for o in c["options"] if o["key"] == (c["recommend"] or c["options"][0]["key"]))
        return opt["edits"]
    return c["edits"]

def build(chosen, date, email, mark=False, base=None):
    """chosen: list of (change, option). Returns {doc: html}."""
    out = {}
    for doc in FILES:
        lines = load(doc, base)
        repl, ins = {}, {}  # start index -> (end, html, cid) ; index -> [(html, cid)]
        for c, opt in chosen:
            for e in edits_for(c, opt):
                if e["doc"] != doc:
                    continue
                a = find(lines, e["start"], doc, c["id"])
                b = find(lines, e["end"], doc, c["id"]) if e.get("end") else a
                assert b >= a, c["id"]
                h = (e.get("html") or "").replace("{DATE}", date).replace("{EMAIL}", email)
                if e["op"] == "insert_after":
                    ins.setdefault(a, []).append((h, c["id"]))
                else:
                    for k, (eb, _, cid2) in repl.items():
                        if not (b < k or a > eb):
                            raise SystemExit(f"{c['id']} overlaps {cid2}")
                    repl[a] = (b, h if e["op"] == "replace" else "", c["id"])
        res, i = [], 0
        while i < len(lines):
            if i in repl:
                b, h, cid = repl[i]
                if mark:
                    res.append(f'<div class="cd" data-c="{cid}">' + "\n".join(lines[i:b + 1]) + "</div>")
                    if h:
                        res.append(f'<div class="ca" data-c="{cid}">{h}</div>')
                elif h:
                    res.append(h)
                last = b
            else:
                res.append(lines[i]); last = i
            for j in range(i, last + 1):
                for h, cid in ins.get(j, []):
                    res.append(f'<div class="ca" data-c="{cid}">{h}</div>' if mark else h)
            i = last + 1
        out[doc] = "\n".join(res)
    return out

if __name__ == "__main__":
    dec = json.load(open(sys.argv[1]))
    date = sys.argv[2] if len(sys.argv) > 2 else dec.pop("_date")
    dec.pop("_date", None)
    outdir = sys.argv[3] if len(sys.argv) > 3 else os.path.join(ROOT, "content")
    p2 = dec.get("P2", {})
    email = p2.get("option") if p2.get("status") == "approved" and p2.get("option") else "admin@strongm8.com"
    chosen = [(c, dec[c["id"]].get("option")) for c in CHANGES if dec.get(c["id"], {}).get("status") == "approved"]
    for doc, h in build(chosen, date, email).items():
        os.makedirs(outdir, exist_ok=True)
        open(os.path.join(outdir, FILES[doc]), "w").write(h)
    print("applied", [c["id"] for c, _ in chosen], "email", email)
