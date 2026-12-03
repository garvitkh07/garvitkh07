#!/usr/bin/env python3
"""Render animated, GitHub-safe SVG cards for the profile README."""
from __future__ import annotations
import json, html
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
DATA = json.loads((ROOT / "data" / "contributions.json").read_text(encoding="utf-8"))
STYLE = """<style>
@keyframes rise{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@keyframes drift{0%{transform:translateX(-18px)}50%{transform:translateX(18px)}100%{transform:translateX(-18px)}}
@keyframes shine{0%{transform:translateX(-220px);opacity:0}12%{opacity:.55}35%,100%{transform:translateX(1000px);opacity:0}}
@keyframes grow{from{transform:scaleY(.08);opacity:.25}to{transform:scaleY(1);opacity:1}}
.in{animation:rise .8s cubic-bezier(.2,.8,.2,1) both}
.fade{animation:fade 1.2s ease both}
.float{animation:float 8s ease-in-out infinite}
.drift{animation:drift 18s ease-in-out infinite}
.shine{animation:shine 8s ease-in-out 1.8s infinite}
.bar{transform-box:fill-box;transform-origin:bottom;animation:grow .9s cubic-bezier(.2,.8,.2,1) both}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>"""
DEFS = """<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f5f8ff"/><stop offset=".52" stop-color="#eff1ff"/><stop offset="1" stop-color="#f9f7ff"/></linearGradient>
<radialGradient id="blue"><stop stop-color="#9ccaff" stop-opacity=".78"/><stop offset="1" stop-color="#a9d4ff" stop-opacity="0"/></radialGradient>
<radialGradient id="violet"><stop stop-color="#c7adff" stop-opacity=".7"/><stop offset="1" stop-color="#d5c4ff" stop-opacity="0"/></radialGradient>
<radialGradient id="mint"><stop stop-color="#9ee7d2" stop-opacity=".55"/><stop offset="1" stop-color="#baf1e4" stop-opacity="0"/></radialGradient>
<linearGradient id="ink"><stop stop-color="#15243c"/><stop offset="1" stop-color="#425a7b"/></linearGradient>
<linearGradient id="green"><stop stop-color="#d9f7e5"/><stop offset=".25" stop-color="#a8ecc3"/><stop offset=".6" stop-color="#55cf8b"/><stop offset="1" stop-color="#13864b"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="25"/></filter></defs>"""

def esc(value): return html.escape(str(value), quote=True)
def panel(w,h,r=20):
    return f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#bg)" stroke="#dfe7f5"/><g filter="url(#blur)" opacity=".82"><ellipse class="drift" cx="125" cy="15" rx="210" ry="95" fill="url(#blue)"/><ellipse class="drift" cx="{w*.7}" cy="{h*.9}" rx="240" ry="110" fill="url(#violet)"/><ellipse class="float" cx="{w*.9}" cy="{h*.12}" rx="170" ry="100" fill="url(#mint)"/></g>'
def save(name,w,h,label,body):
    CARDS.mkdir(parents=True, exist_ok=True)
    out=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}"><title>{esc(label)}</title>{STYLE}{DEFS}{body}</svg>\\n'
    (CARDS/f"{name}.svg").write_text(out, encoding="utf-8")

def render_hero():
    b=panel(880,270,24)+"""
<text x="48" y="55" fill="#667894" font-family="Inter,Arial,sans-serif" font-size="12" font-weight="700" letter-spacing="3.5" class="in">PERSONAL DEVELOPER SPACE</text>
<text x="46" y="128" fill="url(#ink)" font-family="Inter,Arial,sans-serif" font-size="51" font-weight="750" letter-spacing="-1.8" class="in">GARVIT KHANDELWAL</text>
<path d="M48 147 H440" stroke="#7484e5" stroke-width="3" stroke-linecap="round" class="in"/>
<text x="48" y="184" fill="#4b607c" font-family="Georgia,serif" font-size="21" class="in">Building practical software at the intersection of AI and the web.</text>
<g class="in"><rect x="48" y="211" width="112" height="31" rx="15.5" fill="#fff" fill-opacity=".72"/><text x="104" y="231" text-anchor="middle" fill="#3d526f" font-family="Inter,Arial,sans-serif" font-size="11" font-weight="700">AI / ML</text><rect x="170" y="211" width="158" height="31" rx="15.5" fill="#fff" fill-opacity=".72"/><text x="249" y="231" text-anchor="middle" fill="#3d526f" font-family="Inter,Arial,sans-serif" font-size="11" font-weight="700">DEVELOPER TOOLS</text><rect x="338" y="211" width="122" height="31" rx="15.5" fill="#fff" fill-opacity=".72"/><text x="399" y="231" text-anchor="middle" fill="#3d526f" font-family="Inter,Arial,sans-serif" font-size="11" font-weight="700">FULL-STACK</text></g>
<g class="float"><circle cx="770" cy="139" r="67" fill="#fff" fill-opacity=".46" stroke="#fff" stroke-width="2"/><circle cx="770" cy="139" r="53" fill="#e6edff" stroke="#a9b9ed" stroke-width="2"/><text x="770" y="134" text-anchor="middle" fill="#586d9c" font-family="Georgia,serif" font-size="41" font-weight="bold">G</text><text x="770" y="158" text-anchor="middle" fill="#657a9f" font-family="Inter,Arial,sans-serif" font-size="10" letter-spacing="2">GARVIT.EXE</text></g>
<g class="shine"><rect x="-140" y="0" width="90" height="270" fill="#fff" opacity=".35" transform="skewX(-18)"/></g>
<text x="830" y="251" text-anchor="end" fill="#7a89a1" font-family="Inter,Arial,sans-serif" font-size="10" letter-spacing="2">INDIA · 2026</text>"""
    save("hero",880,270,"Garvit Khandelwal — atmospheric developer hero",b)

def render_graph():
    days=DATA["days"]; cell=10.3; step=13.4; x0=78; y0=91
    start=date.fromisoformat(days[0]["date"]); end=date.fromisoformat(days[-1]["date"])
    origin=start-timedelta(days=(start.weekday()+1)%7)
    cols=min(53,(end-origin).days//7+1); peak=max([d["count"] for d in days] or [0]) or 1
    ramp=["#eaf7ef","#ccefd9","#96dfb3","#50c981","#16874e"]
    cells=[]; labels=[]; month_seen=set()
    for d in days:
        dt=date.fromisoformat(d["date"]); col=(dt-origin).days//7
        if col>=cols: continue
        row=(dt.weekday()+1)%7
        level=0 if d["count"]==0 else min(4,1+int(d["count"]/peak*3.99))
        x=x0+col*step; y=y0+row*step
        cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2" fill="{ramp[level]}"><title>{d["date"]}: {d["count"]}</title></rect>')
        if dt.day<=7:
            key=(dt.year,dt.month)
            if key not in month_seen:
                month_seen.add(key); labels.append(f'<text x="{x:.1f}" y="75" fill="#7d8aa0" font-family="Inter,Arial,sans-serif" font-size="10">{dt.strftime("%b")}</text>')
    total=sum(d["count"] for d in days)
    label="Contribution graph" if DATA.get("source")=="GitHub contribution calendar" else "Public commit activity"
    b=panel(880,238,22)+f"""
<text x="38" y="39" fill="#71819a" font-family="Inter,Arial,sans-serif" font-size="10" font-weight="700" letter-spacing="2.5">ACTIVITY</text>
<text x="38" y="63" fill="#243550" font-family="Inter,Arial,sans-serif" font-size="22" font-weight="700" class="in">{label}</text>
<text x="840" y="39" text-anchor="end" fill="#7d8aa0" font-family="Inter,Arial,sans-serif" font-size="10">{esc(DATA["range"]["from"])} — {esc(DATA["range"]["to"])}</text>
<text x="840" y="65" text-anchor="end" fill="#279563" font-family="Inter,Arial,sans-serif" font-size="25" font-weight="700">{total}</text>
{''.join(labels)}{''.join(cells)}
<g fill="#71819a" font-family="Inter,Arial,sans-serif" font-size="9"><text x="35" y="{y0+step+9}">Mon</text><text x="35" y="{y0+3*step+9}">Wed</text><text x="35" y="{y0+5*step+9}">Fri</text></g>
<g transform="translate(680 211)"><text x="0" y="8" fill="#71819a" font-family="Inter,Arial,sans-serif" font-size="9">Less</text>{''.join(f'<rect x="{32+i*16}" y="0" width="11" height="11" rx="2" fill="{ramp[i]}"/>' for i in range(5))}<text x="120" y="8" fill="#71819a" font-family="Inter,Arial,sans-serif" font-size="9">More</text></g>"""
    save("graph",880,238,label,b)

def render_chart():
    months={}
    for d in DATA["days"]:
        k=d["date"][:7]; months[k]=months.get(k,0)+d["count"]
    vals=list(sorted(months.items()))[-12:]; peak=max([v for _,v in vals] or [0]) or 1
    current=0
    for d in reversed(DATA["days"]):
        if not d["count"]: break
        current+=1
    bars=[]
    for i,(month,value) in enumerate(vals):
        x=72+i*62; h=max(3,value/peak*112); y=220-h
        dt=date.fromisoformat(month+"-01")
        bars.append(f'<rect class="bar" style="animation-delay:{i*.055:.3f}s" x="{x}" y="{y:.1f}" width="34" height="{h:.1f}" rx="7" fill="url(#green)"/><text x="{x+17}" y="242" text-anchor="middle" fill="#6e7c94" font-family="Inter,Arial,sans-serif" font-size="9">{dt.strftime("%b")}</text>')
    active=sum(1 for d in DATA["days"] if d["count"]>0)
    total=sum(d["count"] for d in DATA["days"])
    busiest=max(vals,key=lambda x:x[1])[0] if vals else "—"
    b=panel(880,310,22)+f"""
<text x="38" y="40" fill="#71819a" font-family="Inter,Arial,sans-serif" font-size="10" font-weight="700" letter-spacing="2.5">METRICS</text>
<text x="38" y="66" fill="#243550" font-family="Inter,Arial,sans-serif" font-size="22" font-weight="700">Monthly activity</text>
<text x="840" y="42" text-anchor="end" fill="#71819a" font-family="Inter,Arial,sans-serif" font-size="10">LAST 12 MONTHS</text>
<text x="840" y="70" text-anchor="end" fill="#667fe1" font-family="Inter,Arial,sans-serif" font-size="25" font-weight="700">{total}</text>
<g stroke="#d7dfec" stroke-dasharray="3 6" opacity=".8">{''.join(f'<line x1="60" y1="{100+i*40}" x2="820" y2="{100+i*40}"/>' for i in range(4))}</g>
{''.join(bars)}<line x1="60" y1="220" x2="820" y2="220" stroke="#bfcde0"/>
<g class="in"><text x="60" y="274" fill="#6c7c95" font-family="Inter,Arial,sans-serif" font-size="9" letter-spacing="1.2">ACTIVE DAYS</text><text x="60" y="300" fill="#253953" font-family="Inter,Arial,sans-serif" font-size="19" font-weight="700">{active}</text>
<text x="350" y="274" fill="#6c7c95" font-family="Inter,Arial,sans-serif" font-size="9" letter-spacing="1.2">CURRENT STREAK</text><text x="350" y="300" fill="#253953" font-family="Inter,Arial,sans-serif" font-size="19" font-weight="700">{current} days</text>
<text x="640" y="274" fill="#6c7c95" font-family="Inter,Arial,sans-serif" font-size="9" letter-spacing="1.2">MOST ACTIVE MONTH</text><text x="640" y="300" fill="#253953" font-family="Inter,Arial,sans-serif" font-size="19" font-weight="700">{busiest}</text></g>"""
    save("chart",880,310,"Monthly activity chart",b)

def tile(name,eyebrow,title,sub,accent):
    b=panel(286,138,18)+f'<rect x="17" y="18" width="4" height="84" rx="2" fill="{accent}"/><text x="34" y="43" fill="#71819a" font-family="Inter,Arial,sans-serif" font-size="9" font-weight="700" letter-spacing="1.8">{esc(eyebrow)}</text><text x="34" y="76" fill="#243550" font-family="Inter,Arial,sans-serif" font-size="18" font-weight="700">{esc(title)}</text><text x="34" y="101" fill="#667993" font-family="Inter,Arial,sans-serif" font-size="11">{esc(sub)}</text><circle cx="255" cy="29" r="5" fill="{accent}"/>'
    save(name,286,138,eyebrow,b)

def project(name,title,description,lang,accent):
    b=panel(880,136,18)+f'<rect x="0" y="0" width="5" height="136" rx="2.5" fill="{accent}"/><text x="34" y="42" fill="#73829a" font-family="Inter,Arial,sans-serif" font-size="9" font-weight="700" letter-spacing="2">FEATURED PROJECT</text><text x="34" y="72" fill="#20324e" font-family="Inter,Arial,sans-serif" font-size="20" font-weight="700">{esc(title)}</text><text x="34" y="99" fill="#61728c" font-family="Inter,Arial,sans-serif" font-size="12">{esc(description)}</text><text x="830" y="42" text-anchor="end" fill="{accent}" font-family="Inter,Arial,sans-serif" font-size="11" font-weight="700">{esc(lang.upper())}</text><text x="830" y="104" text-anchor="end" fill="#73829a" font-family="Inter,Arial,sans-serif" font-size="10" letter-spacing="1">OPEN PROJECT ↗</text>'
    save(name,880,136,title,b)

def main():
    render_hero(); render_graph(); render_chart()
    tile("tile-focus","CURRENT FOCUS","AI · Security · ML","Exploring ideas and building tools.","#7a84df")
    tile("tile-build","NOW BUILDING","Practical software","From prototypes to reliable products.","#39a985")
    tile("tile-connect","SAY HELLO","Let's collaborate","Projects, ideas and interesting problems.","#aa80de")
    project("repo-vibe-agent","Vibe Agent","Local-first AI developer agent with tools, safety controls, memory and tests.","PYTHON","#6d82e8")
    project("repo-altiora","Altiora","Restaurant ordering platform with Next.js, Supabase and role-aware data access.","TYPESCRIPT","#4ab99b")
    project("repo-sales-dashboard","Sales Analytics Dashboard","Interactive sales reporting and KPI exploration with React and Supabase.","TYPESCRIPT","#a47adf")
    project("repo-solar-forecaster","Solar Panel Defect Forecaster","Team computer-vision project for solar-panel defect analysis.","PYTHON","#5b9eca")
    print("Rendered 10 animated SVG profile cards.")

if __name__=="__main__": main()
