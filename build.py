"""Builds banner.svg and route.svg for the GitHub profile README."""
import random

MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
BG, INK, SOFT, MINT, ROPE = "#0e1512", "#f2f5f1", "#a3b1a8", "#7fd6aa", "#f08a45"
HOLDS = ["#6fcf9f", "#5d7468", "#e9efe9", "#2f6b52", "#f08a45"]

DEFS = '''<pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse"><path d="M50 0H0V50" fill="none" stroke="#fff" stroke-opacity=".035"/></pattern>
    <linearGradient id="wall" x1="0" x2="1"><stop offset="0" stop-color="#18231e"/><stop offset="1" stop-color="#121a16"/></linearGradient>'''

RAPPEL = f'''<path d="M48 -400 L48 0 L45 52 Q40 70 44 90" stroke="{ROPE}" stroke-width="3" fill="none" stroke-linecap="round"/>
      <g fill="none" stroke="#e9efe9" stroke-linecap="round" stroke-linejoin="round">
        <g stroke-width="5"><path d="M44 52 L61 45 L77 51"/><path d="M44 55 L60 59 L77 65"/></g>
        <path d="M44 53 L37 31" stroke-width="7"/><path d="M38 32 L45 22 L48 11" stroke-width="4"/><path d="M37 35 L33 49 L42 63" stroke-width="4"/>
      </g>
      <path d="M75 47h4v9h-4z M75 61h4v9h-4z" fill="#e9efe9"/>
      <circle cx="34" cy="21" r="7.5" fill="#f1d7bd"/><path d="M26.3 20.5 a7.7 7.7 0 0 1 15.4 0 Z" fill="{ROPE}"/>
      <rect x="40" y="49" width="10" height="7" rx="2" fill="#6e7772"/>'''

def flip(frame_a):
    v = "1;0;1" if frame_a else "0;1;0"
    return f'<animate attributeName="opacity" values="{v}" keyTimes="0;.5;1" calcMode="discrete" dur=".7s" repeatCount="indefinite"/>'

CLIMB = f'''<g fill="none" stroke="#e9efe9" stroke-linecap="round" stroke-linejoin="round">
        <path d="M62 54 L66 31" stroke-width="7"/>
        <g>{flip(True)}<path d="M66 33 L72 21 L77 9" stroke-width="4"/><path d="M65 37 L71 43 L77 38" stroke-width="4"/><path d="M62 55 L72 51 L77 60" stroke-width="5"/><path d="M62 57 L64 72 L77 83" stroke-width="5"/></g>
        <g opacity="0">{flip(False)}<path d="M66 33 L73 30 L77 23" stroke-width="4"/><path d="M65 36 L70 21 L77 7" stroke-width="4"/><path d="M62 55 L66 70 L77 77" stroke-width="5"/><path d="M62 57 L73 57 L77 66" stroke-width="5"/></g>
      </g>
      <circle cx="62" cy="21" r="7.5" fill="#f1d7bd"/><path d="M54.3 20.5 a7.7 7.7 0 0 1 15.4 0 Z" fill="{ROPE}"/>
      <rect x="57" y="50" width="10" height="7" rx="2" fill="#6e7772"/>'''

def banner():
    random.seed(7)
    holds = ""
    for k in range(9):
        x, y = 1132 + random.randint(0, 36), 18 + k * 31 + random.randint(-6, 6)
        holds += f'<ellipse cx="{x}" cy="{y}" rx="{random.randint(6,10)}" ry="{random.randint(5,8)}" fill="{HOLDS[k%5]}" transform="rotate({random.randint(-30,30)} {x} {y})"/>'
    def fade(begin):
        return f'<animate attributeName="opacity" from="0" to="1" begin="{begin}s" dur=".9s" fill="freeze"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="Alexander Rohde Jakobsen. IT student in Bergen, graduating June 2027.">
  <defs>{DEFS}<clipPath id="r"><rect width="1200" height="300" rx="18"/></clipPath></defs>
  <g clip-path="url(#r)">
    <rect width="1200" height="300" fill="{BG}"/><rect width="1200" height="300" fill="url(#grid)"/>
    <rect x="1120" width="80" height="300" fill="url(#wall)"/><path d="M1120 0V300" stroke="#fff" stroke-opacity=".07"/>
    {holds}
    <text x="64" y="92" font-family="{MONO}" font-size="17" letter-spacing="3" fill="{MINT}" opacity="0">{fade(.2)}IT STUDENT · BERGEN · GRADUATING JUNE 2027</text>
    <text x="62" y="168" font-family="{SERIF}" font-weight="700" font-size="66" fill="{INK}" opacity="0">{fade(.5)}Alexander Rohde Jakobsen</text>
    <text x="64" y="220" font-family="{SANS}" font-size="23" fill="{SOFT}" opacity="0">{fade(.9)}I build things for the web and the cloud, and coach climbing.<tspan fill="{MINT}"> _<animate attributeName="opacity" values="1;0;1" keyTimes="0;.5;1" calcMode="discrete" dur="1.1s" repeatCount="indefinite"/></tspan></text>
    <g>
      <animateTransform attributeName="transform" type="translate" values="1004 -150; 1004 72" keyTimes="0;1" calcMode="spline" keySplines=".22 .8 .24 1" dur="2.6s" fill="freeze"/>
      <g>
        <animateTransform attributeName="transform" type="rotate" values="-2.2 70 -400; 2.2 70 -400; -2.2 70 -400" keyTimes="0;.5;1" calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1" dur="5s" repeatCount="indefinite"/>
        <g transform="scale(1.46)">
      {RAPPEL}
        </g>
      </g>
    </g>
  </g>
</svg>'''

def route():
    stops = [
        (170, 335, "Kuala Lumpur", "grew up here · A Levels 2023"),
        (370, 285, "HVL, Bergen", "BSc Information Technology · 2024"),
        (570, 235, "Bergen Klatreklubb", "climbing coach · since 2024"),
        (770, 185, "Nettnaut Frontiers", "developer intern · since Jun 2026"),
        (970, 135, "Avo Consulting", "externship · Nov 2026"),
    ]
    start, top = (60, 408), (1125, 82)
    pts = [start] + [(x, y) for x, y, *_ in stops] + [top]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    marks = ""
    for i, (x, y, title, sub) in enumerate(stops):
        marks += f'''
    <circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{HOLDS[i%5]}" stroke-opacity=".5"><animate attributeName="r" values="13;22;13" dur="3s" begin="{i*.5}s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".5;0;.5" dur="3s" begin="{i*.5}s" repeatCount="indefinite"/></circle>
    <ellipse cx="{x}" cy="{y}" rx="13" ry="10" fill="{HOLDS[i%5]}" transform="rotate({-20+i*13} {x} {y})"/>
    <text x="{x-12}" y="{y+34}" font-family="{SANS}" font-weight="600" font-size="16" fill="{INK}">{title}</text>
    <text x="{x-12}" y="{y+53}" font-family="{MONO}" font-size="11.5" fill="{SOFT}">{sub}</text>'''
    random.seed(3)
    confetti = ""
    for k in range(14):
        cx, cy = top[0] + random.randint(-55, 55), top[1] + random.randint(-70, -5)
        confetti += f'<rect x="{cx}" y="{cy}" width="6" height="9" rx="1.5" fill="{HOLDS[k%5]}" opacity="0" transform="rotate({random.randint(0,90)} {cx} {cy})"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.8;.83;.97;1" dur="16s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" additive="sum" values="0 0;0 0;0 26" keyTimes="0;.8;1" dur="16s" repeatCount="indefinite"/></rect>'
    grass = "".join(f'<circle cx="{x}" cy="416" r="5" fill="#2f6b52"/>' for x in range(6, 1200, 14))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 450" width="1200" height="450" role="img" aria-label="The route so far: grew up in Kuala Lumpur, A Levels 2023. HVL in Bergen, BSc Information Technology from 2024. Climbing coach at Bergen Klatreklubb since 2024. Developer intern at Nettnaut Frontiers since June 2026. Externship at Avo Consulting, November 2026. Graduating June 2027, next hold: a first job in tech.">
  <defs>{DEFS}<clipPath id="r"><rect width="1200" height="450" rx="18"/></clipPath></defs>
  <g clip-path="url(#r)">
    <rect width="1200" height="450" fill="{BG}"/><rect width="1200" height="450" fill="url(#grid)"/>
    <rect y="416" width="1200" height="34" fill="#18231e"/>{grass}
    <text x="64" y="74" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{MINT}">THE ROUTE SO FAR</text>
    <text font-family="{SERIF}" font-weight="700" font-size="36" fill="{INK}"><tspan x="62" y="122">From Kuala Lumpur</tspan><tspan x="62" y="164">to a first job in tech.</tspan></text>
    <path d="{d}" fill="none" stroke="{ROPE}" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 9"/>
    {marks}
    <circle cx="{top[0]}" cy="{top[1]}" r="9" fill="none" stroke="{MINT}" stroke-width="4"/>
    <text x="{top[0]-70}" y="46" text-anchor="end" font-family="{SANS}" font-weight="600" font-size="16" fill="{MINT}">June 2027 · graduation</text>
    <text x="{top[0]-70}" y="64" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{SOFT}">next hold: a first job in tech</text>
    {confetti}
    <g>
      <animateMotion path="{d}" dur="16s" keyPoints="0;1;1" keyTimes="0;.8;1" calcMode="linear" repeatCount="indefinite"/>
      <g transform="translate(-62 -68) scale(.8)">
      {CLIMB}
      </g>
    </g>
  </g>
</svg>'''

open("banner.svg", "w").write(banner())
open("route.svg", "w").write(route())
