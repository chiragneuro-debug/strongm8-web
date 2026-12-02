"""Builds out/final-view/index.html: the approved policies, clean, for a last read."""
import os, json
B = os.path.dirname(__file__)
docs = [("terms", "Terms of Use"), ("privacy", "Privacy Policy"), ("refunds", "Refund and Returns Policy")]
body = {k: open(os.path.join(B, "out", "final", f"{k}.html")).read() for k, _ in docs}
tabs = "".join(f'<a href="#{k}">{t}</a>' for k, t in docs)
secs = "".join(f'<section id="{k}" class="doc"><h2>{t}</h2>{body[k]}</section>' for k, t in docs)
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>StrongM8 final policies</title>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Inter:wght@500;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE: the signed, final legal bundle: plain, exact, calm.
   IDEA: three printed policies in one binder with tabbed dividers.
   PICTURE: the divider tabs and the clean text itself.
   COLOUR and TYPE: paper and ink, StrongM8 navy for tabs; Source Serif text, Inter labels.
   LAYOUT: one 720px reading column, sticky tab row. */
:root{{color-scheme:light dark;--bg:light-dark(#fbfbfa,#14171b);--card:light-dark(#fff,#1c2026);--ink:light-dark(#1c2630,#e8ebef);--muted:light-dark(#5f6979,#a3acb9);--line:light-dark(#e3e7ed,#2c323a);--navy:light-dark(#2b4c7e,#8fb0e0)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 "Source Serif 4",Georgia,serif;overflow-x:clip}}
.wrap{{max-width:760px;margin:0 auto;padding:0 max(4vw,16px) 60px}}
header{{padding:34px 0 12px;font-family:Inter,system-ui,sans-serif}}h1{{font-size:clamp(28px,5vw,38px);line-height:1.1;margin:0 0 8px}}
header p{{color:var(--muted);margin:0;font-size:15px;line-height:1.5}}
nav{{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);display:flex;gap:6px;padding:10px 0;overflow-x:auto;font-family:Inter,sans-serif;z-index:2}}
nav a{{flex:none;padding:8px 14px;border-radius:999px;border:1px solid var(--line);color:var(--navy);text-decoration:none;font-weight:600;font-size:14px;background:var(--card)}}
.doc{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px clamp(16px,4vw,34px);margin:20px 0;scroll-margin-top:64px}}
.doc h2{{font-family:Inter,sans-serif;font-size:26px;line-height:1.15;margin:0 0 16px}}
.doc p{{margin:0 0 .85em}}.doc ul{{margin:0 0 .85em 1.2em;padding:0}}.doc li{{margin:.25em 0}}a{{color:var(--navy);overflow-wrap:anywhere}}
</style></head><body><div class="wrap">
<header><h1>StrongM8 policies: final text</h1><p>All 41 approved changes applied, with your choices: under-18s with a guardian, admin@strongm8.com, 14 days’ notice of price changes, data deleted 1 year after a client leaves, onboarding fee refundable before the onboarding call. Not published yet. “[the date the new website goes live]” gets the real date when it is.</p></header>
<nav>{tabs}</nav>{secs}</div></body></html>"""
os.makedirs(os.path.join(B, "out", "final-view"), exist_ok=True)
open(os.path.join(B, "out", "final-view", "index.html"), "w").write(page)
print("ok")
