# -*- coding: utf-8 -*-
"""Build kulmus/index.html — a copy of index.html for visitors coming from Kulmus.

Same page, three differences:
  1. both lead forms carry a hidden field  מקור = קולמוס  (shows in the lead email)
  2. a thin strip at the top about the 150 free Kulmus credits
  3. robots = noindex (canonical already points to the root page), so Google
     keeps ranking only the main page

Run automatically by deploy.ps1 before every push, so the copy never goes stale.
Do NOT edit kulmus/index.html by hand — edit index.html and redeploy.
"""
import io, os, sys

here = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(here, "index.html"), encoding="utf-8").read()
s = src


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit("make_kulmus: expected %d x %r, found %d — index.html changed, update this script" % (count, old[:60], n))
    s = s.replace(old, new)


rep('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">',
    '<meta name="robots" content="noindex,follow">')

rep('<input type="hidden" name="from_name" value="ביטוח חכם למשכנתא">',
    '<input type="hidden" name="from_name" value="ביטוח חכם למשכנתא">\n'
    '        <input type="hidden" name="מקור" value="קולמוס">', count=2)

rep('<body>\n',
    '<body>\n'
    '<div class="kulmus-strip" style="background:var(--gold-soft);color:var(--text);text-align:center;'
    'font-size:15.5px;line-height:1.5;padding:9px 16px;border-bottom:1px solid var(--line)">'
    '🤝 <b>בשיתוף קולמוס:</b> סוגרים ביטוח חיים למשכנתא, בביטוח חדש או בניוד, '
    'ומקבלים <b>150 קרדיטים מתנה</b> לקולמוס</div>\n')

out_dir = os.path.join(here, "kulmus")
os.makedirs(out_dir, exist_ok=True)
with io.open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8", newline="") as f:
    f.write(s)  # no comment before <!doctype> — that would switch the page to quirks mode
print("make_kulmus: kulmus/index.html written")
