"""Builds out/index.html: the review page where Chirag approves each legal change."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from apply import CHANGES, load, find, build, norm

DOCS = {"terms": "Terms of Use", "privacy": "Privacy Policy", "refunds": "Refund and Returns Policy"}
DATE = "[the date it goes live]"

def before_html(e, cid):
    lines = load(e["doc"])
    a = find(lines, e["start"], e["doc"], cid)
    b = find(lines, e["end"], e["doc"], cid) if e.get("end") else a
    if e["op"] == "insert_after":
        return None, norm(lines[a])[:140]
    return "\n".join(lines[a:b + 1]), None

def edit_view(e, cid, email="admin@strongm8.com"):
    bh, anchor = before_html(e, cid)
    after = (e.get("html") or "").replace("{DATE}", DATE).replace("{EMAIL}", email)
    return {"doc": e["doc"], "op": e["op"], "before": bh, "anchor": anchor, "after": after}

items = []
for c in CHANGES:
    it = {k: c[k] for k in ("id", "doc", "section", "title", "why", "recommend")}
    if c["options"]:
        it["options"] = [{"key": o["key"], "label": o["label"], "edits": [edit_view(e, c["id"]) for e in o["edits"]]} for o in c["options"]]
    else:
        it["edits"] = [edit_view(e, c["id"]) for e in c["edits"]]
    items.append(it)

rec = [(c, c["recommend"] or (c["options"][0]["key"] if c["options"] else None)) for c in CHANGES]
drafts = build(rec, DATE, "admin@strongm8.com", mark=True)
data = json.dumps({"items": items, "drafts": drafts, "docs": DOCS}, ensure_ascii=False).replace("<", "\\u003c")
tpl = open(os.path.join(os.path.dirname(__file__), "review_template.html")).read()
open(os.path.join(os.path.dirname(__file__), "out", "index.html"), "w").write(tpl.replace("__DATA__", data))
print("wrote out/index.html", len(items), "changes")
