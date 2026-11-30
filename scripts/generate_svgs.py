"""Generates the animated SVG assets for the GitHub profile README."""
import html
import os
import random
import sys

OUT = sys.argv[1]
random.seed(7)

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Ubuntu, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, 'DejaVu Sans Mono', 'Courier New', monospace"
MONO_CH = 0.6  # approx advance width of a monospace glyph, in em


def esc(s):
    return html.escape(s, quote=True)


def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("wrote", path)


BASE_CSS = f"""
.sans{{font-family:{SANS}}}
.mono{{font-family:{MONO}}}
.fu{{animation:fu .9s cubic-bezier(.2,.7,.2,1) both}}
@keyframes fu{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.spin{{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}}
.spin.r{{animation-direction:reverse;animation-duration:55s}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@media (prefers-reduced-motion: reduce){{
  *{{animation:none!important}}
}}
"""


def shimmer_gradient(gid, x1, period, colors):
    """Horizontal gradient that slides forever (seamless because first == last stop)."""
    n = len(colors) - 1
    stops = "".join(f'<stop offset="{i / n:.3f}" stop-color="{c}"/>' for i, c in enumerate(colors))
    return (
        f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="0" x2="{x1 + period}" y2="0" spreadMethod="repeat">'
        f"{stops}"
        f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{period} 0" dur="6s" repeatCount="indefinite"/>'
        f"</linearGradient>"
    )


def rotating_border_gradient(gid, c1, c2, dur="6s"):
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset=".5" stop-color="{c2}" stop-opacity=".15"/><stop offset="1" stop-color="{c2}"/>'
        f'<animateTransform attributeName="gradientTransform" type="rotate" from="0 .5 .5" to="360 .5 .5" dur="{dur}" repeatCount="indefinite"/>'
        f"</linearGradient>"
    )


# --------------------------------------------------------------------------- hero
def hero():
    W, H = 1000, 320
    particles = []
    for _ in range(34):
        x = random.uniform(20, W - 20)
        y = random.uniform(140, H + 10)
        r = random.choice([0.9, 1.2, 1.5, 2.0])
        d = random.uniform(6, 13)
        delay = -random.uniform(0, 13)
        col = random.choice(["#a5b4fc", "#c084fc", "#67e8f9", "#ffffff"])
        particles.append(
            f'<circle class="p" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}" '
            f'style="animation-duration:{d:.1f}s;animation-delay:{delay:.1f}s"/>'
        )

    pills = ["MERN", "Next.js", "Django", "PyTorch", "Deep Learning"]
    fs, gap = 13, 12
    widths = [len(p) * fs * MONO_CH + 30 for p in pills]
    total = sum(widths) + gap * (len(pills) - 1)
    x = W / 2 - total / 2
    pill_svg = []
    for i, (p, w) in enumerate(zip(pills, widths)):
        pill_svg.append(
            f'<g class="fu" style="animation-delay:{1.3 + i * 0.12:.2f}s">'
            f'<rect x="{x:.1f}" y="244" width="{w:.1f}" height="30" rx="15" fill="#ffffff" fill-opacity=".06" stroke="url(#bd)" stroke-width="1"/>'
            f'<text class="mono" x="{x + w / 2:.1f}" y="264" font-size="{fs}" fill="#d4d4f7" text-anchor="middle">{esc(p)}</text>'
            f"</g>"
        )
        x += w + gap

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Muhaiminul Rashid Shad — Full-Stack Developer · ML Researcher · CS Grad Student</title>
<style>{BASE_CSS}
.b1{{animation:b1 16s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}}
.b2{{animation:b2 19s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}}
.b3{{animation:b3 13s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}}
@keyframes b1{{to{{transform:translate(220px,70px) scale(1.25)}}}}
@keyframes b2{{to{{transform:translate(-260px,-60px) scale(.85)}}}}
@keyframes b3{{to{{transform:translate(-120px,120px) scale(1.3)}}}}
.p{{opacity:0;animation-name:rise;animation-timing-function:linear;animation-iteration-count:infinite}}
@keyframes rise{{0%{{opacity:0;transform:translateY(0)}}20%{{opacity:.9}}100%{{opacity:0;transform:translateY(-170px)}}}}
</style>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0a1f"/><stop offset="1" stop-color="#140a2e"/></linearGradient>
  <filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="55"/></filter>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#ffffff" fill-opacity=".07"/></pattern>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  {shimmer_gradient("name", 220, 560, ["#818cf8", "#c084fc", "#f0abfc", "#22d3ee", "#818cf8"])}
  {rotating_border_gradient("bd", "#818cf8", "#22d3ee")}
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g filter="url(#blur)" opacity=".75">
    <circle class="b1" cx="180" cy="70" r="150" fill="#6366f1"/>
    <circle class="b2" cx="820" cy="250" r="160" fill="#a855f7"/>
    <circle class="b3" cx="600" cy="20" r="110" fill="#06b6d4" fill-opacity=".7"/>
  </g>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <circle class="spin" cx="905" cy="62" r="88" fill="none" stroke="#a5b4fc" stroke-opacity=".22" stroke-dasharray="3 9"/>
  <circle class="spin r" cx="905" cy="62" r="58" fill="none" stroke="#67e8f9" stroke-opacity=".18" stroke-dasharray="14 10"/>
  <circle class="spin r" cx="88" cy="276" r="70" fill="none" stroke="#c084fc" stroke-opacity=".2" stroke-dasharray="2 7"/>
  {"".join(particles)}
  <text class="mono fu" x="{W / 2}" y="104" font-size="15" letter-spacing="5" fill="#67e8f9" text-anchor="middle" style="animation-delay:.15s">HELLO, WORLD — I'M</text>
  <g class="fu" style="animation-delay:.4s">
    <text class="sans" x="{W / 2}" y="170" font-size="56" font-weight="800" fill="url(#name)" text-anchor="middle" filter="url(#glow)" opacity=".55">Muhaiminul Rashid Shad</text>
    <text class="sans" x="{W / 2}" y="170" font-size="56" font-weight="800" fill="url(#name)" text-anchor="middle">Muhaiminul Rashid Shad</text>
  </g>
  <text class="sans fu" x="{W / 2}" y="214" font-size="19" fill="#c7c9e8" text-anchor="middle" style="animation-delay:.8s">Full-Stack Developer  <tspan fill="#818cf8">◆</tspan>  ML Researcher  <tspan fill="#c084fc">◆</tspan>  CS Grad Student</text>
  {"".join(pill_svg)}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>
"""
    write("hero.svg", svg)


# --------------------------------------------------------------------------- about terminal
P, K, S, PU, T, CM = "#22d3ee", "#c084fc", "#86efac", "#8b949e", "#e6edf3", "#6b7280"


def about():
    W = 1000
    lines = [
        ("cmd", [("$ ", P), ("whoami", T)]),
        ("out", [("Muhaiminul Rashid Shad", "#ffffff"), ("  # full-stack dev & ML researcher", CM)]),
        ("out", []),
        ("cmd", [("$ ", P), ("cat about.json", T)]),
        ("out", [("{", PU)]),
        ("out", [('  "education"', K), (": ", PU), ('"MSc in CSE @ United International University"', S), (",", PU)]),
        ("out", [('  "stack"    ', K), (": ", PU), ("[", PU), ('"MERN"', S), (", ", PU), ('"Next.js"', S), (", ", PU), ('"Django"', S), ("],", PU)]),
        ("out", [('  "building" ', K), (": ", PU), ('"Nexus — a developer collaboration platform"', S), (",", PU)]),
        ("out", [('  "research" ', K), (": ", PU), ('"Video Moment Retrieval · multi-modal DL"', S), (",", PU)]),
        ("out", [('  "next"     ', K), (": ", PU), ('"Publishing in ML/DL — watch this space"', S), (",", PU)]),
        ("out", [('  "someday"  ', K), (": ", PU), ('"Game development :D"', S)]),
        ("out", [("}", PU)]),
        ("cmd", [("$ ", P)]),
    ]
    fs, lh, top, left = 16, 27, 78, 32
    H = top + lh * len(lines) + 18
    defs, body = [], []
    t = 0.5
    for i, (kind, toks) in enumerate(lines):
        y = top + i * lh
        text = "".join(s for s, _ in toks)
        n = max(len(text), 1)
        dur = n * 0.075 if kind == "cmd" else max(0.12, n * 0.009)
        defs.append(
            f'<clipPath id="c{i}"><rect x="0" y="{y - lh + 6}" width="{W}" height="{lh}">'
            f'<animate attributeName="width" values="0;0;{W}" keyTimes="0;{t / (t + dur):.4f};1" begin="0s" dur="{t + dur:.2f}s" fill="freeze"/>'
            f"</rect></clipPath>"
        )
        spans = "".join(f'<tspan fill="{c}">{esc(s)}</tspan>' for s, c in toks)
        body.append(f'<text class="mono" x="{left}" y="{y}" font-size="{fs}" xml:space="preserve" clip-path="url(#c{i})">{spans}</text>')
        t += dur + (0.45 if kind == "cmd" else 0.05)
    cursor_y = top + (len(lines) - 1) * lh
    cursor_x = left + 2 * fs * MONO_CH + 2
    body.append(
        f'<rect class="cur" x="{cursor_x:.1f}" y="{cursor_y - fs + 2}" width="{fs * 0.6:.1f}" height="{fs + 3}" fill="{P}" style="animation-delay:{t:.2f}s"/>'
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">About me: MSc in CSE at United International University. Building full-stack apps with MERN, Next.js and Django. Currently building Nexus. Researched Video Moment Retrieval and multi-modal deep learning. Planning to publish in ML/DL. Game development someday.</title>
<style>{BASE_CSS}
.cur{{opacity:0;animation:blink 1.05s step-end infinite}}
@keyframes blink{{0%{{opacity:1}}50%{{opacity:0}}}}
.glow{{animation:pulse 5s ease-in-out infinite alternate}}
@keyframes pulse{{from{{opacity:.35}}to{{opacity:.8}}}}
</style>
<defs>
  {"".join(defs)}
  {rotating_border_gradient("bd", "#818cf8", "#22d3ee", "8s")}
  <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2030"/><stop offset="1" stop-color="#151926"/></linearGradient>
  <radialGradient id="rg" cx="1" cy="0" r="1"><stop offset="0" stop-color="#6366f1" stop-opacity=".35"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#win)">
  <rect width="{W}" height="{H}" fill="#0d1117"/>
  <rect class="glow" width="{W}" height="{H}" fill="url(#rg)"/>
  <rect width="{W}" height="40" fill="url(#bar)"/>
  <circle cx="24" cy="20" r="6.5" fill="#ff5f57"/><circle cx="46" cy="20" r="6.5" fill="#febc2e"/><circle cx="68" cy="20" r="6.5" fill="#28c840"/>
  <text class="mono" x="{W / 2}" y="25" font-size="13" fill="#8b949e" text-anchor="middle">shad@github: ~</text>
  {"".join(body)}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="16" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>
"""
    write("about.svg", svg)


# --------------------------------------------------------------------------- section headers
def header(slug, num, title):
    W, H = 1000, 100
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">{esc(title)}</title>
<style>{BASE_CSS}
.ul{{transform-box:fill-box;transform-origin:center;animation:ul 1.1s .5s cubic-bezier(.2,.7,.2,1) both}}
@keyframes ul{{from{{transform:scaleX(0)}}}}
.dot{{animation:dot 2.4s ease-in-out infinite}}
@keyframes dot{{50%{{opacity:.25}}}}
</style>
<defs>
  {shimmer_gradient("g", 300, 400, ["#a5b4fc", "#c084fc", "#67e8f9", "#a5b4fc"])}
  <linearGradient id="u" x1="0" x2="1"><stop offset="0" stop-color="#6366f1" stop-opacity="0"/><stop offset=".5" stop-color="#a855f7"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></linearGradient>
</defs>
<text class="mono fu" x="{W / 2}" y="26" font-size="14" letter-spacing="5" fill="#67e8f9" text-anchor="middle"><tspan class="dot">●</tspan> {num}</text>
<text class="sans fu" x="{W / 2}" y="68" font-size="32" font-weight="800" fill="url(#g)" text-anchor="middle" style="animation-delay:.15s">{esc(title)}</text>
<rect class="ul" x="{W / 2 - 110}" y="84" width="220" height="3" rx="1.5" fill="url(#u)"/>
</svg>
"""
    write(f"headers/{slug}.svg", svg)


# --------------------------------------------------------------------------- divider
def divider():
    W, H = 1000, 10
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">
<style>
.mv{{animation:mv 4.5s cubic-bezier(.6,0,.4,1) infinite}}
@keyframes mv{{from{{transform:translateX(-260px)}}to{{transform:translateX({W + 60}px)}}}}
@media (prefers-reduced-motion: reduce){{.mv{{animation:none;transform:translateX({W / 2 - 100}px)}}}}
</style>
<defs>
  <linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="#6366f1" stop-opacity="0"/><stop offset=".5" stop-color="#8b5cf6" stop-opacity=".45"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></linearGradient>
  <linearGradient id="h" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#e0e7ff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <filter id="gl"><feGaussianBlur stdDeviation="2"/></filter>
</defs>
<rect y="4" width="{W}" height="2" rx="1" fill="url(#l)"/>
<g class="mv"><rect y="3" width="200" height="4" rx="2" fill="url(#h)" filter="url(#gl)"/><rect y="4.25" width="200" height="1.5" fill="url(#h)"/></g>
</svg>
"""
    write("divider.svg", svg)


# --------------------------------------------------------------------------- project cards
STATUS = {
    "IN PROGRESS": "#fbbf24",
    "LIVE": "#4ade80",
    "SHIPPED": "#67e8f9",
    "RESEARCH": "#c084fc",
    "ML PIPELINE": "#60a5fa",
}


def card(slug, W, kicker, title, initial, lines, chips, status, c1, c2):
    H = 260
    sc = STATUS[status]
    sfs = 12
    sw = len(status) * (sfs * MONO_CH + 1.5) + 40
    sx = W - 32 - sw

    chip_svg, x = [], 32
    for i, ch in enumerate(chips):
        w = len(ch) * 12.5 * MONO_CH + 26
        chip_svg.append(
            f'<g class="fu" style="animation-delay:{0.7 + i * 0.1:.2f}s">'
            f'<rect x="{x:.1f}" y="196" width="{w:.1f}" height="30" rx="9" fill="{c1}" fill-opacity=".12" stroke="{c1}" stroke-opacity=".45"/>'
            f'<text class="mono" x="{x + w / 2:.1f}" y="215.5" font-size="12.5" fill="#e5e7eb" text-anchor="middle">{esc(ch)}</text></g>'
        )
        x += w + 10

    tag = "".join(
        f'<text class="sans fu" x="32" y="{136 + i * 25}" font-size="16.5" fill="#c9d1d9" style="animation-delay:{0.45 + i * 0.1:.2f}s">{esc(l)}</text>'
        for i, l in enumerate(lines)
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">{esc(title)} — {esc(kicker.title())}. {esc(" ".join(lines))}</title>
<style>{BASE_CSS}
.blob{{animation:blob 12s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}}
@keyframes blob{{to{{transform:translate(-{W * 0.35:.0f}px,60px) scale(1.3)}}}}
.sh{{animation:sh 7s ease-in-out infinite}}
@keyframes sh{{0%,60%{{transform:translateX(-300px) skewX(-20deg)}}100%{{transform:translateX({W + 200}px) skewX(-20deg)}}}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 1.8s ease-out infinite}}
@keyframes pulse{{from{{transform:scale(1);opacity:.8}}to{{transform:scale(3.2);opacity:0}}}}
.ic{{transform-box:fill-box;transform-origin:center;animation:float 4s ease-in-out infinite alternate}}
@keyframes float{{to{{transform:translateY(-4px) rotate(-4deg)}}}}
</style>
<defs>
  <linearGradient id="ig" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  {rotating_border_gradient("bd", c1, c2)}
  <linearGradient id="shg" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="45"/></filter>
  <filter id="ish" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="{c1}" flood-opacity=".55"/></filter>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#ffffff" stroke-opacity=".035"/></pattern>
  <clipPath id="cl"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#cl)">
  <rect width="{W}" height="{H}" fill="#0d1117"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <g filter="url(#blur)" opacity=".5">
    <circle class="blob" cx="{W - 60}" cy="20" r="110" fill="{c1}"/>
    <circle cx="{W * 0.25:.0f}" cy="{H + 40}" r="90" fill="{c2}" fill-opacity=".6"/>
  </g>
  <rect class="sh" x="0" y="-20" width="160" height="{H + 40}" fill="url(#shg)"/>
  <g class="ic">
    <rect x="32" y="30" width="56" height="56" rx="15" fill="url(#ig)" filter="url(#ish)"/>
    <rect x="32.5" y="30.5" width="55" height="55" rx="14.5" fill="none" stroke="#fff" stroke-opacity=".25"/>
    <text class="sans" x="60" y="68.5" font-size="27" font-weight="800" fill="#fff" text-anchor="middle">{esc(initial)}</text>
  </g>
  <text class="mono fu" x="106" y="52" font-size="12.5" letter-spacing="2" fill="{c2}" style="animation-delay:.1s">{esc(kicker)}</text>
  <text class="sans fu" x="105" y="85" font-size="29" font-weight="800" fill="#ffffff" style="animation-delay:.25s">{esc(title)}</text>
  <g>
    <rect x="{sx:.1f}" y="30" width="{sw:.1f}" height="28" rx="14" fill="{sc}" fill-opacity=".1" stroke="{sc}" stroke-opacity=".5"/>
    <circle class="pulse" cx="{sx + 17:.1f}" cy="44" r="4" fill="{sc}"/>
    <circle cx="{sx + 17:.1f}" cy="44" r="4" fill="{sc}"/>
    <text class="mono" x="{sx + 29:.1f}" y="48.5" font-size="{sfs}" letter-spacing="1.5" font-weight="700" fill="{sc}">{esc(status)}</text>
  </g>
  {tag}
  {"".join(chip_svg)}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#bd)" stroke-width="2"/>
</svg>
"""
    write(f"projects/{slug}.svg", svg)


hero()
about()
divider()
for slug, num, title in [
    ("about", "01", "About Me"),
    ("stack", "02", "Tech Stack"),
    ("projects", "03", "Software Projects"),
    ("ml", "04", "AI & ML Research"),
    ("stats", "05", "GitHub Activity"),
]:
    header(slug, num, title)

card("nexus", 1000, "DEVELOPER COLLABORATION PLATFORM", "Nexus", "N",
     ["Discover projects, find teammates and collaborate in a shared workspace.",
      "Think GitHub meets Trello — built for developers who want to ship together."],
     ["Kanban Board", "Real-time Chat", "Notifications", "Activity Tracking", "WebSockets"],
     "IN PROGRESS", "#6366f1", "#22d3ee")
card("dineflow", 600, "RESTAURANT MANAGEMENT", "DineFlow", "D",
     ["Customer ordering, live order tracking and table", "reservations — plus an admin analytics suite."],
     ["Order Tracking", "Reservations", "RBAC"], "LIVE", "#f97316", "#f472b6")
card("uplink", 600, "JOB BOARD PLATFORM", "UpLink", "U",
     ["Seeker, employer & admin roles with a live-preview", "resume builder and keyword-based job alerts."],
     ["Resume → PDF", "Job Alerts", "Analytics"], "LIVE", "#22c55e", "#2dd4bf")
card("soullift", 600, "MENTAL HEALTH PLATFORM", "SoulLift", "S",
     ["Connects patients with certified therapists —", "booking, expert blogs and tracked courses."],
     ["Appointments", "Courses", "Secure Auth"], "SHIPPED", "#ec4899", "#c084fc")
card("gearsync", 600, "VEHICLE SERVICE MANAGEMENT", "GearSync", "G",
     ["Three-role JavaFX desktop app with in-app", "messaging, parts inventory and PDF invoices."],
     ["Messaging", "Inventory", "Invoices"], "SHIPPED", "#f59e0b", "#f87171")
card("vmr", 600, "UNDERGRAD THESIS", "Video Moment Retrieval", "V",
     ["Tackling temporal misalignment with a custom", "surveillance dataset & multi-modal encoder."],
     ["200 Videos", "622 Classes", "Raspberry Pi"], "RESEARCH", "#a855f7", "#818cf8")
card("saasrevcast", 600, "REVENUE FORECASTING", "SaaSRevCast", "R",
     ["Forecasting SaaS revenue over 2,500+ records", "with Optuna-tuned models and SHAP insights."],
     ["XGBoost", "30+ Trials", "SHAP"], "ML PIPELINE", "#06b6d4", "#60a5fa")
