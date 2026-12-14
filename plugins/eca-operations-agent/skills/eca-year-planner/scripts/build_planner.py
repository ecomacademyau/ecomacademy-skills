#!/usr/bin/env python3
"""ECA Year Planner: build the one-page HTML planner and the spreadsheet from plan.json.

Usage: python3 build_planner.py plan.json --out "Brand 2027 Plan"
Writes <out>.html and <out>.xlsx (or <out>.csv when openpyxl is missing).
Prepared by Ecommerce Academy.
"""
import argparse
import calendar
import csv
import html
import json
import sys

T = {
    "green": "#3DD62B", "green_dark": "#2FB61F", "green_tint": "#E8FAE6",
    "black": "#0A0A0A", "ink": "#1A1A1A", "g1": "#2C2C2C", "g2": "#555555",
    "g3": "#999999", "line": "#E0E0E0", "bg": "#F5F5F5", "card": "#FFFFFF",
    "warning": "#F5A623", "info": "#4A90E2",
}

MARK = ('<svg viewBox="0 0 310 285" fill="none" xmlns="http://www.w3.org/2000/svg" class="mark">'
        '<g stroke="#3DD62B" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">'
        '<path d="M31 254V121M105 254V60M179 254V158"/><path d="M20 254h270"/>'
        '<path d="M120 96 205 40l74 48"/><path d="M279 31v57h-57"/></g></svg>')

TYPES = {"Sale": "#D0021B", "Launch": "#2FB61F", "Event": "#4A90E2", "Seasonal": "#F5A623",
         "Series": "#8E5BD9", "Ads": "#1A1A1A", "Other": "#999999"}
BANNED = ("sprint", "first_90", "goal", "target", "targets", "revenue", "history", "share", "lever_target")


def esc(v):
    return html.escape(str(v if v is not None else ""))


def month_name(m, short=True):
    y, mo = m.split("-")
    return (calendar.month_abbr if short else calendar.month_name)[int(mo)]


def find_banned(obj, path=""):
    hits = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in BANNED:
                hits.append(f"{path}{k}")
            hits += find_banned(v, f"{path}{k}.")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits += find_banned(v, f"{path}{i}.")
    return hits


def validate(p):
    errs = []
    for k in ("brand", "year", "months"):
        if k not in p:
            errs.append(f"missing '{k}'")
    if len(p.get("months", [])) != 12:
        errs.append(f"months must have 12 entries, has {len(p.get('months', []))}")
    for i, m in enumerate(p.get("months", [])):
        for k in ("month", "campaign", "project"):
            if k not in m:
                errs.append(f"months[{i}] missing '{k}'")
        t = (m.get("campaign") or {}).get("type")
        if t and t not in TYPES:
            errs.append(f"months[{i}] campaign type '{t}' not one of {list(TYPES)}")
    bad = find_banned(p)
    if bad:
        errs.append("this is a planning tool, not a forecast or sprint: remove " + ", ".join(bad))
    if errs:
        sys.exit("plan.json problems:\n  " + "\n  ".join(errs))


# ---------------------------------------------------------------- HTML

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:%(bg)s;color:%(ink)s;font-family:Montserrat,Arial,sans-serif;font-size:12px;line-height:1.4}
.page{max-width:1240px;margin:0 auto;padding:18px}
.disp{font-family:'Nunito Sans',Arial,sans-serif;font-weight:900;text-transform:uppercase;letter-spacing:-.03em}
.eyebrow{font-weight:700;text-transform:uppercase;letter-spacing:.12em;font-size:9px;color:%(green_dark)s}
.hero{background:%(black)s;color:#fff;border-radius:12px;padding:18px 22px;display:grid;grid-template-columns:1fr auto;gap:18px;align-items:center}
.brandrow{display:flex;align-items:center;gap:8px;margin-bottom:8px}
.mark{width:26px;height:24px}
.wordmark{font-family:'Nunito Sans',Arial,sans-serif;font-weight:900;font-style:italic;text-transform:uppercase;font-size:12px;letter-spacing:.02em}
.hero h1{font-size:34px;line-height:1}
.hero h1 span{color:%(green)s}
.hero .sub{color:#cfcfcf;margin-top:6px;max-width:680px;font-size:12.5px}
.glance{display:flex;gap:18px;text-align:center}
.glance .num{font-family:'Nunito Sans',Arial,sans-serif;font-weight:900;font-size:36px;color:%(green)s;line-height:1}
.glance .l{color:#bbb;font-size:9.5px;text-transform:uppercase;letter-spacing:.1em;font-weight:700;margin-top:3px}
.hero .eyebrow{color:%(green)s}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}
.stat{background:%(card)s;border-radius:12px;padding:8px 12px;border:1px solid %(line)s}
.chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:4px}
.chip{border:1px solid %(line)s;border-radius:999px;padding:2px 9px;font-size:10.5px;font-weight:600}
.chip span{color:%(g2)s;font-weight:500}
.band{background:%(green_tint)s;border:1px solid %(green)s;border-radius:12px;padding:7px 12px;margin-bottom:10px;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.band b{font-weight:700}
.quarters{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.qhead{border-bottom:3px solid %(black)s;padding-bottom:3px;margin-bottom:6px}
.qhead .disp{font-size:16px}
.qhead .theme{font-size:10.5px;color:%(ink)s;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card{background:%(card)s;border:1px solid %(line)s;border-radius:12px;padding:8px 10px;margin-bottom:7px;position:relative}
.card.busy{box-shadow:inset 4px 0 0 %(black)s}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:4px}
.mname{font-family:'Nunito Sans',Arial,sans-serif;font-weight:900;text-transform:uppercase;font-size:15px;letter-spacing:-.02em}
.pill{display:inline-block;border-radius:999px;padding:1px 8px;font-size:9px;font-weight:700;color:#fff;text-transform:uppercase;letter-spacing:.06em}
.tag{display:inline-block;border-radius:999px;padding:1px 7px;font-size:8.5px;font-weight:700;background:%(black)s;color:%(green)s;text-transform:uppercase;letter-spacing:.06em;margin-left:4px}
.tags{margin-bottom:5px}
.row{margin-top:4px}
.row .t{font-weight:600;font-size:11.5px;line-height:1.25}
.row .r{color:%(g2)s;font-size:9.5px;line-height:1.3;margin-top:1px}
.cont{color:%(g3)s;font-weight:600}
.rep{color:%(green_dark)s;font-weight:700}
.dates{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.date{background:%(card)s;border:1px solid %(line)s;border-radius:999px;padding:2px 9px;font-size:10px}
.date b{color:%(green_dark)s}
.foot{display:flex;justify-content:space-between;color:%(g3)s;font-size:9.5px;margin-top:8px;border-top:1px solid %(line)s;padding-top:6px}
.foot .p{font-weight:700;color:%(ink)s}
.legend{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.legend .k{display:inline-flex;align-items:center;gap:4px}
.dot{width:8px;height:8px;border-radius:50%%;display:inline-block}
@media (max-width:900px){.quarters{grid-template-columns:1fr 1fr}.stats{grid-template-columns:1fr}.hero{grid-template-columns:1fr}}
@media (max-width:560px){.quarters,.stats{grid-template-columns:1fr}}
@page{size:A4 landscape;margin:7mm}
@media print{
 body{background:#fff;font-size:10px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .page{max-width:none;padding:0}
 .hero{padding:10px 16px}.hero h1{font-size:24px}.glance .num{font-size:24px}.hero .sub{font-size:10px}
 .stats{margin:6px 0;gap:6px}.stat{padding:4px 8px}.chip{font-size:9px;padding:1px 7px}
 .band{padding:4px 10px;margin-bottom:6px;font-size:9.5px}
 .card{padding:5px 8px;margin-bottom:5px;break-inside:avoid}
 .row .r{display:none}.mname{font-size:12px}.row .t{font-size:9.5px}
 .quarters{gap:7px}.dates{margin-top:3px}.date{font-size:8.5px;padding:1px 7px}
 .foot{margin-top:4px;padding-top:3px}
}
""" % T


def card_html(m):
    c = m.get("campaign") or {}
    pr = m.get("project") or {}
    ctype = c.get("type") or "Other"
    colour = TYPES.get(ctype, TYPES["Other"])
    cls = ["card"]
    if m.get("season") == "busy":
        cls.append("busy")
    tags = f'<span class="pill" style="background:{colour}">{esc(ctype)}</span>'
    if m.get("season") == "busy":
        tags += '<span class="tag">Busy</span>'
    for t in m.get("tags") or []:
        if t.lower() != ctype.lower():
            tags += f'<span class="tag">{esc(t)}</span>'
    rep = '<span class="rep">Repeat: </span>' if c.get("past") else ""
    camp = f'<div class="t">{rep}{esc(c.get("title"))}</div>'
    if c.get("reason"):
        camp += f'<div class="r">{esc(c["reason"])}</div>'
    if pr.get("continues"):
        proj = f'<div class="t"><span class="cont">Continues:</span> {esc(pr.get("title"))}</div>'
    else:
        span = f' <span class="cont">({esc(pr["span"])})</span>' if pr.get("span") else ""
        proj = f'<div class="t">{esc(pr.get("title"))}{span}</div>'
        if pr.get("reason"):
            proj += f'<div class="r">{esc(pr["reason"])}</div>'
    return (f'<div class="{" ".join(cls)}">'
            f'<div class="top"><span class="mname">{esc(month_name(m["month"], False))}</span></div>'
            f'<div class="tags">{tags}</div>'
            f'<div class="row"><div class="eyebrow">Campaign</div>{camp}</div>'
            f'<div class="row"><div class="eyebrow">Project</div>{proj}</div></div>')


def build_html(p):
    months = p["months"]
    quarters = p.get("quarters") or [{"q": f"Q{i + 1}"} for i in range(4)]
    qcols = []
    for qi in range(4):
        q = quarters[qi] if qi < len(quarters) else {"q": f"Q{qi + 1}"}
        ms = months[qi * 3:(qi + 1) * 3]
        label = f'{month_name(ms[0]["month"])} to {month_name(ms[-1]["month"])}'
        qcols.append(
            f'<div><div class="qhead"><div><span class="disp">{esc(q.get("q"))}</span> '
            f'<span class="eyebrow" style="color:{T["g2"]}">{label}</span></div>'
            f'<div class="theme">{esc(q.get("theme", ""))}</div></div>'
            + "".join(card_html(m) for m in ms) + "</div>")

    launches = p.get("launches") or []
    projects = p.get("projects") or []
    lchips = "".join(f'<span class="chip">{esc(l.get("title"))} <span>{esc(month_name(l["month"]) if l.get("month") else "")}</span></span>'
                     for l in launches) or '<span class="chip"><span>No new products planned</span></span>'

    def pspan(x):
        a, b = x.get("start"), x.get("end")
        if a and b and a != b:
            return f"{month_name(a)} to {month_name(b)}"
        return month_name(a) if a else ""
    pchips = "".join(f'<span class="chip">{esc(x.get("title"))} <span>{esc(pspan(x))}</span></span>'
                     for x in projects) or '<span class="chip"><span>None yet</span></span>'
    strip = (f'<div class="stats"><div class="stat"><div class="eyebrow">New products launching</div>'
             f'<div class="chips">{lchips}</div></div>'
             f'<div class="stat"><div class="eyebrow">Big projects</div><div class="chips">{pchips}</div></div></div>')

    n_events = sum(1 for m in months if (m.get("campaign") or {}).get("type") in ("Event", "Seasonal", "Sale"))
    glance = (f'<div class="glance"><div><div class="num">{len(launches)}</div><div class="l">Launches</div></div>'
              f'<div><div class="num">{len(projects)}</div><div class="l">Projects</div></div>'
              f'<div><div class="num">{n_events}</div><div class="l">Events and sales</div></div></div>')

    dates = "".join(f'<span class="date"><b>{esc(d.get("date"))}</b> {esc(d.get("label"))}</span>'
                    for d in (p.get("key_dates") or []))
    used = []
    for m in months:
        t = (m.get("campaign") or {}).get("type") or "Other"
        if t not in used:
            used.append(t)
    legend = "".join(f'<span class="k"><span class="dot" style="background:{TYPES[k]}"></span>{esc(k)}</span>'
                     for k in TYPES if k in used)
    title_year = esc(p["year"])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['brand'])} {title_year} Plan · Ecommerce Academy</title>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:ital,wght@0,700;0,800;0,900;1,900&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">
<div class="hero"><div>
<div class="brandrow">{MARK}<span class="wordmark">Ecommerce Academy&trade;</span></div>
<div class="eyebrow">Year planner · Marketing plan</div>
<h1 class="disp">{esc(p['brand'])} <span>{title_year}</span> plan</h1>
<div class="sub">{esc(p.get('headline', ''))}</div></div>
{glance}</div>
{strip}
<div class="quarters">{''.join(qcols)}</div>
<div class="dates">{dates}</div>
<div class="foot"><div class="legend"><span>Campaign type:</span>{legend}<span>· Bold edge = busy month</span></div>
<div class="p">Prepared by Ecommerce Academy</div></div>
</div></body></html>"""


# ---------------------------------------------------------------- spreadsheet

def build_xlsx(p, path):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation

    head_fill = PatternFill("solid", fgColor="0A0A0A")
    head_font = Font(bold=True, color="3DD62B", name="Arial")
    tint = PatternFill("solid", fgColor="E8FAE6")
    thin = Border(bottom=Side(style="thin", color="E0E0E0"))
    wrap = Alignment(wrap_text=True, vertical="top")

    def header(ws, row, cols):
        for i, c in enumerate(cols, 1):
            cell = ws.cell(row=row, column=i, value=c)
            cell.fill, cell.font = head_fill, head_font
            cell.alignment = Alignment(vertical="center", wrap_text=True)

    def widths(ws, ws_widths):
        for i, w in enumerate(ws_widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w

    def rows(ws, start, data):
        for i, vals in enumerate(data):
            for j, v in enumerate(vals, 1):
                c = ws.cell(row=start + i, column=j, value=v)
                c.alignment, c.border = wrap, thin

    status = DataValidation(type="list", formula1='"Not started,Planning,In progress,Done,Moved"', allow_blank=True)
    wb = Workbook()

    pl = wb.active
    pl.title = "Plan"
    pl["A1"] = f"{p['brand']} {p['year']} plan"
    pl["A1"].font = Font(bold=True, size=14, name="Arial")
    pl["A2"] = p.get("headline", "")
    cols = ["Month", "Quarter", "Campaign", "Type", "Repeat of a past campaign", "Why", "Project", "Project runs",
            "Why this project", "Key dates", "Tags", "Owner", "Status"]
    header(pl, 4, cols)
    data = []
    for i, m in enumerate(p["months"]):
        c, pr = m.get("campaign") or {}, m.get("project") or {}
        data.append([month_name(m["month"], False) + " " + m["month"].split("-")[0], f"Q{i // 3 + 1}",
                     c.get("title"), c.get("type"), "Yes" if c.get("past") else "", c.get("reason"),
                     ("Continues: " if pr.get("continues") else "") + (pr.get("title") or ""), pr.get("span", ""),
                     pr.get("reason", ""), ", ".join(m.get("dates") or []), ", ".join(m.get("tags") or []),
                     "", "Not started"])
    rows(pl, 5, data)
    pl.add_data_validation(status)
    status.add("M5:M16")
    widths(pl, [14, 8, 34, 10, 10, 40, 34, 13, 40, 24, 16, 14, 13])
    pl.freeze_panes = "C5"
    pl.cell(row=18, column=1, value="Prepared by Ecommerce Academy").font = Font(bold=True, color="2FB61F")

    lp = wb.create_sheet("Launches and projects")
    header(lp, 1, ["Kind", "What", "Starts", "Ends or launches", "Why", "Owner", "Status"])
    data = [["New product", l.get("title"), "", month_name(l["month"], False) if l.get("month") else "", l.get("reason", ""), "", "Not started"]
            for l in p.get("launches") or []]
    data += [[x.get("kind", "Project"), x.get("title"), month_name(x["start"], False) if x.get("start") else "",
              month_name(x["end"], False) if x.get("end") else "", x.get("reason", ""), "", "Not started"]
             for x in p.get("projects") or []]
    rows(lp, 2, data)
    status2 = DataValidation(type="list", formula1='"Not started,Planning,In progress,Done,Moved"', allow_blank=True)
    lp.add_data_validation(status2)
    status2.add(f"G2:G{max(2, len(data) + 1)}")
    widths(lp, [16, 34, 12, 16, 44, 14, 13])

    if p.get("past_campaigns"):
        pc = wb.create_sheet("Past campaigns")
        header(pc, 1, ["Campaign", "When it ran", "How it went", "In this year's plan"])
        rows(pc, 2, [[x.get("title"), x.get("month"), x.get("how"), "Yes" if x.get("chosen") else ""]
                     for x in p["past_campaigns"]])
        widths(pc, [40, 14, 16, 18])

    nt = wb.create_sheet("Notes")
    nt["A1"] = "How this plan was made"
    nt["A1"].font = Font(bold=True, size=13, name="Arial")
    r = 3
    ans = p.get("answers") or {}
    if ans:
        nt.cell(row=r, column=1, value="Your answers").font = Font(bold=True); r += 1
        for k, label in (("launches", "New products"), ("events", "Events"), ("projects", "New projects"),
                         ("past", "Past campaigns to bring back"), ("fixed", "Fixed this year")):
            if ans.get(k):
                nt.cell(row=r, column=1, value=f"{label}: {ans[k]}"); r += 1
        r += 1
    if p.get("sources"):
        nt.cell(row=r, column=1, value="What was read").font = Font(bold=True); r += 1
        for s in p["sources"]:
            nt.cell(row=r, column=1, value=s); r += 1
        r += 1
    if p.get("next_steps"):
        nt.cell(row=r, column=1, value="Next steps").font = Font(bold=True); r += 1
        for s in p["next_steps"]:
            nt.cell(row=r, column=1, value=s); r += 1
        r += 1
    nt.cell(row=r, column=1, value="Prepared by Ecommerce Academy").font = Font(bold=True, color="2FB61F")
    nt.column_dimensions["A"].width = 110
    wb.save(path)


def build_csv(p, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Month", "Campaign", "Type", "Why", "Project", "Runs", "Why", "Key dates"])
        for m in p["months"]:
            c, pr = m.get("campaign") or {}, m.get("project") or {}
            w.writerow([m["month"], c.get("title"), c.get("type"), c.get("reason"), pr.get("title"),
                        pr.get("span", ""), pr.get("reason", ""), ", ".join(m.get("dates") or [])])
        w.writerow([])
        w.writerow(["Prepared by Ecommerce Academy"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.plan, encoding="utf-8") as f:
        p = json.load(f)
    validate(p)
    with open(a.out + ".html", "w", encoding="utf-8") as f:
        f.write(build_html(p))
    print("wrote", a.out + ".html")
    try:
        import openpyxl  # noqa: F401
        build_xlsx(p, a.out + ".xlsx")
        print("wrote", a.out + ".xlsx")
    except ImportError:
        build_csv(p, a.out + ".csv")
        print("openpyxl not installed: wrote", a.out + ".csv instead")


if __name__ == "__main__":
    main()
