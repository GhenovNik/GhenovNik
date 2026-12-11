#!/usr/bin/env python3
"""Banner v3 — reitar0-style: boot-log terminal + categorized skills. GitHub-safe SMIL (loops only)."""
import html, random
from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(exist_ok=True)
W, H = 1180, 610

DARK = dict(
    bg="#030712", panel="#0F172A", bar="#0B1222",
    border="rgba(255,255,255,.08)", text="#F8FAFC", muted="#94A3B8", dim="#64748B",
    a1="#7C3AED", a2="#22D3EE", a3="#10B981", ok="#34D399", prompt="#F472B6",
    bgg1="#1D4ED8", bgg2="#7C3AED", bgg3="#10B981", bggo=".12",
    noiseo="0.04", scano=".05", glasso="0.05",
    pillfill="rgba(148,163,184,.06)", pillstroke="rgba(148,163,184,.35)",
)
LIGHT = dict(
    bg="#FFFFFF", panel="#F8FAFC", bar="#EEF2F7",
    border="rgba(15,23,42,.08)", text="#0F172A", muted="#475569", dim="#64748B",
    a1="#2563EB", a2="#06B6D4", a3="#10B981", ok="#059669", prompt="#DB2777",
    bgg1="#2563EB", bgg2="#06B6D4", bgg3="#10B981", bggo=".05",
    noiseo="0.03", scano=".04", glasso="0.35",
    pillfill="rgba(15,23,42,.03)", pillstroke="rgba(15,23,42,.18)",
)

BOOT = [
    ("cmd",  "$ ssh ghenov@dev-harness"),
    ("out",  "> starting pipeline..."),
    ("hdr",  "agents"),
    ("ok",   "lead · implementer · reviewer"),
    ("ok",   "curator: schedules the work"),
    ("hdr",  "gates"),
    ("ok",   "spec: testable criteria"),
    ("ok",   "checks: bound to commit"),
    ("ok",   "review: verdict on exact head"),
    ("hdr",  "guardrails"),
    ("ok",   "hooks: rules live in code"),
    ("ok",   "human approves what matters"),
    ("hdr",  "rollout"),
    ("ok",   "smoke check · rollback"),
    ("bar",  "deploy"),
    ("status", "status: ONLINE"),
    ("tail", "python · typescript · agents"),
    ("await", "> _ awaiting input"),
]

PHRASES = [
    "AI Engineer (Agentic Systems)",
    "Multi-Agent Dev Pipeline Builder",
    "Guardrails in Code, Not Prompts",
    "Human-in-the-Loop Automation",
]

SKILL_GROUPS = [
    ("AI / AGENTS", ["Claude SDK", "MCP", "LLM Integration", "RAG", "Prompt Eng"]),
    ("LANGUAGES",   ["Python", "TypeScript", "JavaScript"]),
    ("FRONTEND",    ["React", "Next.js", "D3.js"]),
    ("INFRA / QA",  ["Docker", "GitHub Actions", "pytest", "Playwright"]),
]

MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"
SANS = "-apple-system,'SF Pro Display','Segoe UI',Helvetica,Arial,sans-serif"

ICONS = dict(
    pin="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z",
    cap="M12 3L1 9l11 6 9-4.9V17h2V9L12 3zM5 13.2V17c0 1.7 3.1 3 7 3s7-1.3 7-3v-3.8l-7 3.8-7-3.8z",
    target="M12 2a10 10 0 100 20 10 10 0 000-20zm0 16a6 6 0 110-12 6 6 0 010 12zm0-9.5a3.5 3.5 0 100 7 3.5 3.5 0 000-7z",
    mail="M2 4a2 2 0 00-2 2v12a2 2 0 002 2h20a2 2 0 002-2V6a2 2 0 00-2-2H2zm10 8L2.5 6h19L12 12zm0 2.4L22 8v10H2V8l10 6.4z",
    github="M12 .5C5.7.5.7 5.6.7 11.9c0 5 3.2 9.3 7.7 10.8.6.1.8-.2.8-.5v-2c-3.1.7-3.8-1.3-3.8-1.3-.5-1.3-1.2-1.7-1.2-1.7-1-.7.1-.7.1-.7 1.1.1 1.7 1.2 1.7 1.2 1 1.7 2.6 1.2 3.3.9.1-.7.4-1.2.7-1.5-2.5-.3-5.2-1.3-5.2-5.7 0-1.3.4-2.3 1.2-3.1-.1-.3-.5-1.5.1-3 0 0 1-.3 3.1 1.2a10.6 10.6 0 015.7 0C18 4.9 19 5.2 19 5.2c.6 1.6.2 2.8.1 3 .7.9 1.2 1.9 1.2 3.2 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.2v3.2c0 .3.2.7.8.5a11.3 11.3 0 007.6-10.7C23.3 5.6 18.3.5 12 .5z",
    linkedin="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.2 8.4h4.6V23H.2V8.4zM8.2 8.4h4.4v2h.1c.6-1.2 2.1-2.4 4.4-2.4 4.7 0 5.6 3.1 5.6 7.1V23h-4.6v-6.9c0-1.7 0-3.8-2.3-3.8s-2.7 1.8-2.7 3.7V23H8.2V8.4z",
)


def esc(s): return html.escape(s, quote=False)


def titlebar(A, p, x, y, w, title):
    A(f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="18" fill="{p["bar"]}"/>')
    A(f'<rect x="{x}" y="{y+24}" width="{w}" height="16" fill="{p["bar"]}"/>')
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        A(f'<circle cx="{x+24+i*19}" cy="{y+20}" r="5.5" fill="{c}"/>')
    A(f'<text x="{x+w/2}" y="{y+25}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{p["muted"]}">{esc(title)}</text>')


def icon(A, p, name, x, y, size=15, color=None):
    sc = size / 24
    A(f'<g transform="translate({x},{y}) scale({sc:.3f})"><path d="{ICONS[name]}" fill="{color or p["a2"]}"/></g>')


def build(p):
    s = []; A = s.append
    A(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Nicolai Ghenov, AI Engineer (Agentic Systems)">')
    A(f'<title>Nicolai Ghenov — GhenovNik</title>')
    A('<defs>')
    A(f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["a2"]}"/><stop offset="1" stop-color="{p["a3"]}"/></linearGradient>')
    A(f'''<linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{p['a2']}"><animate attributeName="stop-color" values="{p['a2']};{p['a1']};{p['a2']}" dur="8s" repeatCount="indefinite"/></stop>
      <stop offset="1" stop-color="{p['a3']}"><animate attributeName="stop-color" values="{p['a3']};{p['a2']};{p['a3']}" dur="8s" repeatCount="indefinite"/></stop>
    </linearGradient>''')
    A(f'''<linearGradient id="shimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{p['a1']}" stop-opacity="0"/><stop offset=".5" stop-color="{p['a2']}" stop-opacity=".9"/><stop offset="1" stop-color="{p['a3']}" stop-opacity="0"/>
      <animate attributeName="x1" values="-1;1" dur="6s" repeatCount="indefinite"/><animate attributeName="x2" values="0;2" dur="6s" repeatCount="indefinite"/>
    </linearGradient>''')
    for i, c in enumerate([p['bgg1'], p['bgg2'], p['bgg3']], 1):
        A(f'<radialGradient id="bgGlow{i}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{c}" stop-opacity="{p["bggo"]}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    A(f'<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF" stop-opacity="{p["glasso"]}"/><stop offset=".4" stop-color="#FFF" stop-opacity="0"/></linearGradient>')
    A(f'<linearGradient id="scanGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["a2"]}" stop-opacity="0"/><stop offset="0.5" stop-color="{p["a2"]}" stop-opacity="0.20"/><stop offset="1" stop-color="{p["a2"]}" stop-opacity="0"/></linearGradient>')
    for nm, c in [("blobViolet", p["a1"]), ("blobCyan", p["a2"]), ("blobEmerald", p["a3"])]:
        A(f'<radialGradient id="{nm}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{c}" stop-opacity="{p["bggo"]}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    A(f'<linearGradient id="borderShimmer" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["a1"]}"/><stop offset="0.5" stop-color="{p["a2"]}"/><stop offset="1" stop-color="{p["a3"]}"/></linearGradient>')
    A('<filter id="blurLg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>')
    A('<filter id="tinyGlow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="0.7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    A('<filter id="noise"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>')
    A(f'<clipPath id="canvas"><rect width="{W}" height="{H}" rx="24"/></clipPath>')

    LX, LY, LW, LH = 40, 40, 470, H - 80
    RX, RY = 540, 40
    RW, RH = W - 540 - 40, H - 80
    A(f'<clipPath id="leftClip"><rect x="{LX}" y="{LY}" width="{LW}" height="{LH}" rx="18"/></clipPath>')

    ty = RY + 132
    tx0 = RX + 40 + 26
    slot, cycle = 4.0, 4.0 * len(PHRASES)
    for i, ph in enumerate(PHRASES):
        wpx = round(len(ph) * 10.6 + 6)
        t0 = i * slot
        steps = max(6, len(ph) // 2)
        vals, times = [], []
        for k in range(steps + 1):
            vals.append(f"{round(wpx*k/steps,1)}"); times.append(f"{round((t0+1.6*k/steps)/cycle,4)}")
        vals += [f"{wpx}", "0"]; times += [f"{round((t0+slot-.05)/cycle,4)}", f"{round((t0+slot)/cycle,4)}"]
        if float(times[0]) != 0: vals.insert(0, "0"); times.insert(0, "0")
        if float(times[-1]) != 1: vals.append("0"); times.append("1")
        A(f'<clipPath id="type{i}"><rect x="{tx0}" y="{ty-20}" height="28" width="0"><animate attributeName="width" values="{";".join(vals)}" keyTimes="{";".join(times)}" calcMode="discrete" dur="{cycle}s" repeatCount="indefinite"/></rect></clipPath>')
    A('</defs>')

    A(f'<g clip-path="url(#canvas)">')
    A(f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>')
    A(f'''<g filter="url(#blurLg)">
    <circle cx="255" cy="220" r="150" fill="url(#blobViolet)" opacity="0.9"><animate attributeName="opacity" values="0.7;1;0.7" dur="9s" repeatCount="indefinite"/></circle>
    <circle cx="800" cy="150" r="170" fill="url(#blobCyan)" opacity="0.85"><animate attributeName="opacity" values="1;0.65;1" dur="11s" repeatCount="indefinite"/></circle>
    <circle cx="990" cy="480" r="160" fill="url(#blobEmerald)" opacity="0.8"><animate attributeName="opacity" values="0.6;0.95;0.6" dur="13s" repeatCount="indefinite"/></circle>
    <circle cx="140" cy="510" r="130" fill="url(#blobCyan)" opacity="0.8"><animate attributeName="opacity" values="0.85;0.55;0.85" dur="10s" repeatCount="indefinite"/></circle></g>''')
    A(f'<rect width="{W}" height="{H}" filter="url(#noise)" opacity="{p["noiseo"]}"/>')
    random.seed(7)
    A(f'<g fill="{p["text"]}">')
    for i in range(10):
        cx = random.randint(80, W-80); cy = random.randint(520, 600)
        r = random.choice([1.1, 1.3, 1.5]); dur = random.randint(10, 16)
        dx = random.randint(-12, 12); dy = random.randint(380, 500)
        A(f'<circle cx="{cx}" cy="{cy}" r="{r}" opacity="0.45"><animateTransform attributeName="transform" type="translate" values="0 0;{dx} -{dy}" dur="{dur}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0.55;0" dur="{dur}s" repeatCount="indefinite"/></circle>')
    A('</g>')

    # LEFT: boot-log
    A(f'<rect x="{LX}" y="{LY}" width="{LW}" height="{LH}" rx="18" fill="{p["panel"]}" stroke="{p["border"]}"/>')
    titlebar(A, p, LX, LY, LW, "ghenov@dev-harness: ~ — zsh")
    A('<g clip-path="url(#leftClip)">')
    A(f'<rect x="{LX}" width="{LW}" height="46" fill="url(#scanGrad)" opacity="0.6"><animate attributeName="y" values="{LY+2};{LY+LH-48};{LY+2}" dur="5s" repeatCount="indefinite"/></rect>')
    bx = LX + 30
    by = LY + 68
    lh = 25.5
    n_hdr = 0
    for i, (kind, txt) in enumerate(BOOT):
        y = by + i * lh
        if kind == "cmd":
            A(f'<text x="{bx}" y="{y}" font-family="{MONO}" font-size="14.5" xml:space="preserve"><tspan fill="{p["prompt"]}" font-weight="700">$ </tspan><tspan fill="{p["text"]}" font-weight="600">{esc(txt[2:])}</tspan></text>')
        elif kind == "out":
            A(f'<text x="{bx}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{p["muted"]}" xml:space="preserve">{esc(txt)}</text>')
        elif kind == "hdr":
            joint = "┌" if n_hdr == 0 else "├"
            n_hdr += 1
            A(f'<text x="{bx}" y="{y}" font-family="{MONO}" font-size="14.5" xml:space="preserve"><tspan fill="{p["dim"]}">{joint}[ </tspan><tspan fill="url(#accent)" font-weight="700">{esc(txt)}</tspan><tspan fill="{p["dim"]}"> ]</tspan></text>')
        elif kind == "ok":
            A(f'<text x="{bx}" y="{y}" font-family="{MONO}" font-size="14.5" xml:space="preserve"><tspan fill="{p["dim"]}">│ </tspan><tspan fill="{p["text"]}">{esc(txt)}</tspan><tspan fill="{p["ok"]}" font-weight="700"> ✓</tspan></text>')
        elif kind == "bar":
            A(f'<text x="{bx}" y="{y}" font-family="{MONO}" font-size="14.5" xml:space="preserve"><tspan fill="{p["dim"]}">│ </tspan><tspan fill="{p["text"]}">{esc(txt)}</tspan></text>')
            bar_x = bx + 105
            A(f'<rect x="{bar_x}" y="{y-12}" width="150" height="9" rx="4.5" fill="{p["pillfill"]}" stroke="{p["pillstroke"]}" stroke-width="1"/>')
            A(f'''<rect x="{bar_x}" y="{y-12}" width="0" height="9" rx="4.5" fill="url(#accent)">
              <animate attributeName="width" values="0;146;146;146" keyTimes="0;.35;.9;1" dur="6s" repeatCount="indefinite"/></rect>''')
            A(f'<text x="{bar_x+162}" y="{y}" font-family="{MONO}" font-size="14" fill="{p["muted"]}">97%</text>')
        elif kind == "status":
            A(f'<text x="{bx}" y="{y}" font-family="{MONO}" font-size="14.5" xml:space="preserve"><tspan fill="{p["dim"]}">│ </tspan><tspan fill="{p["text"]}">status: </tspan><tspan fill="{p["ok"]}" font-weight="700">ONLINE</tspan></text>')
            A(f'<circle cx="{bx+205}" cy="{y-5}" r="4" fill="{p["ok"]}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>')
        elif kind == "tail":
            A(f'<text x="{bx}" y="{y}" font-family="{MONO}" font-size="14.5" xml:space="preserve"><tspan fill="{p["dim"]}">└ </tspan><tspan fill="{p["muted"]}">{esc(txt)}</tspan></text>')
        elif kind == "await":
            A(f'<text x="{bx}" y="{y+6}" font-family="{MONO}" font-size="14.5" xml:space="preserve"><tspan fill="{p["prompt"]}" font-weight="700">&gt; </tspan><tspan fill="{p["muted"]}">_ awaiting input</tspan></text>')
            A(f'<rect x="{bx+152}" y="{y-6}" width="9" height="17" fill="{p["a2"]}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    A('</g>')

    # RIGHT
    A(f'<rect x="{RX}" y="{RY}" width="{RW}" height="{RH}" rx="18" fill="{p["panel"]}" stroke="{p["border"]}"/>')
    titlebar(A, p, RX, RY, RW, "ghenov@dev — zsh")
    cx0 = RX + 40
    A(f'''<text x="{cx0}" y="{RY+92}" font-family="{SANS}" font-size="38" font-weight="800" letter-spacing="-.5"><tspan fill="{p['text']}">Hi \U0001F44B I'm </tspan><tspan fill="url(#nameGrad)">Nicolai Ghenov</tspan></text>''')
    A(f'<text x="{cx0}" y="{ty}" font-family="{MONO}" font-size="18" font-weight="700" fill="{p["prompt"]}">&gt;</text>')
    for i, ph in enumerate(PHRASES):
        A(f'<g clip-path="url(#type{i})"><text x="{tx0}" y="{ty}" font-family="{MONO}" font-size="18" font-weight="600" fill="url(#accent)" xml:space="preserve">{esc(ph)}</text></g>')
    xs, kts = [], []
    for i, ph in enumerate(PHRASES):
        end_x = tx0 + round(len(ph) * 10.6) + 4
        t0 = i * slot
        xs += [f"{tx0-2}", f"{end_x}", f"{end_x}"]
        kts += [f"{round(t0/cycle,4)}", f"{round((t0+1.6)/cycle,4)}", f"{round((t0+slot-.06)/cycle,4)}"]
    xs.append(f"{tx0-2}"); kts.append("1")
    A(f'''<rect y="{ty-16}" width="11" height="21" fill="{p["a2"]}">
      <animate attributeName="x" dur="{cycle}s" repeatCount="indefinite" calcMode="linear" keyTimes="{";".join(kts)}" values="{";".join(xs)}"/>
      <animate attributeName="opacity" values="1;0" keyTimes="0;0.5" calcMode="discrete" dur="1.05s" repeatCount="indefinite"/></rect>''')
    r1 = ty + 44
    icon(A, p, "pin", cx0, r1 - 13, 15)
    A(f'<text x="{cx0+22}" y="{r1}" font-family="{SANS}" font-size="16" fill="{p["text"]}">Wilsonville, OR · Remote US</text>')
    icon(A, p, "cap", cx0 + 268, r1 - 13, 15)
    A(f'<text x="{cx0+292}" y="{r1}" font-family="{SANS}" font-size="16" fill="{p["text"]}">Law degree → fullstack → AI</text>')
    r2 = r1 + 33
    icon(A, p, "target", cx0, r2 - 13, 15)
    A(f'<text x="{cx0+22}" y="{r2}" font-family="{SANS}" font-size="16"><tspan fill="{p["text"]}">Current focus: </tspan><tspan fill="{p["ok"]}" font-weight="700">Dev Harness — multi-agent dev pipeline</tspan></text>')
    r3 = r2 + 33
    icon(A, p, "mail", cx0, r3 - 13, 15)
    A(f'<text x="{cx0+22}" y="{r3}" font-family="{SANS}" font-size="16" fill="{p["muted"]}">nickg.rundev@gmail.com</text>')
    def group(x, y, label, pills):
        A(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{p["dim"]}" letter-spacing="2">{esc(label)}</text>')
        px = x
        for pill in pills:
            wp = round(len(pill) * 7.6 + 26)
            A(f'''<g filter="url(#tinyGlow)"><rect x="{px}" y="{y+10}" width="{wp}" height="28" rx="14" fill="{p['pillfill']}" stroke="{p['pillstroke']}" stroke-width="1"/><text x="{px+wp/2}" y="{y+28.5}" text-anchor="middle" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{p['text']}">{esc(pill)}</text></g>''')
            px += wp + 10
        return px
    gy = r3 + 38
    group(cx0, gy, *SKILL_GROUPS[0])
    gy += 62
    endx = group(cx0, gy, *SKILL_GROUPS[1])
    group(max(endx + 26, cx0 + 330), gy, *SKILL_GROUPS[2])
    gy += 62
    group(cx0, gy, *SKILL_GROUPS[3])
    fy = RY + RH - 46
    A(f'<line x1="{cx0}" y1="{fy-24}" x2="{RX+RW-40}" y2="{fy-24}" stroke="{p["border"]}" stroke-width="1"/>')
    A(f'<a href="https://github.com/GhenovNik" target="_blank"><g filter="url(#tinyGlow)">')
    icon(A, p, "github", cx0, fy - 8, 18, p['muted'])
    A(f'<text x="{cx0+26}" y="{fy+6}" font-family="{SANS}" font-size="14.5" font-weight="600" fill="{p["text"]}">GhenovNik</text></g></a>')
    A(f'<a href="https://linkedin.com/in/nick-ghenov" target="_blank"><g filter="url(#tinyGlow)">')
    icon(A, p, "linkedin", cx0 + 180, fy - 8, 18, p['muted'])
    A(f'<text x="{cx0+206}" y="{fy+6}" font-family="{SANS}" font-size="14.5" font-weight="600" fill="{p["text"]}">in/nick-ghenov</text></g></a>')

    A(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="23" fill="none" stroke="{p["border"]}" stroke-width="1"/>')
    A(f'''<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="23" fill="none" stroke="url(#borderShimmer)" stroke-width="2" stroke-linecap="round" stroke-dasharray="300 3216" opacity="0.9">
      <animate attributeName="stroke-dashoffset" from="3516" to="0" dur="9s" repeatCount="indefinite"/></rect>''')
    A('</g></svg>')
    return "\n".join(s)


for name, pal in [("dark", DARK), ("light", LIGHT)]:
    f = OUT / f"{name}.svg"
    f.write_text(build(pal), encoding="utf-8")
    print(f, len(f.read_text()))
