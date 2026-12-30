"""Generates the terminal panels used by README.md.

Edit the data below and run:  python3 scripts/build_assets.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- content
INFO = [
    ("role", "I build AI agents that talk, plan and act"),
    ("school", "CS @ Polaris School of Technology"),
    ("year", "3rd"),
    ("location", "Bengaluru, India"),
    ("focus", "AI agents, voice, MCP, full stack"),
    ("shipped", "Valzy, ZUVEES, KubeStellar (IFoS)"),
    ("open_to", "AI, dev tooling, things that leave the screen"),
]
EXPERIENCE = [  # newest first, like git log
    ("Apr - Sep 2026", "Intern", "Valzy", "valzy.co.in"),
    ("Jul - Dec 2025", "Software Engineer Intern", "ZUVEES", "Bengaluru, on-site"),
    ("Jun - Aug 2025", "IFoS Intern", "KubeStellar", "open source, remote"),
]
STACK = [
    ("languages", ["Python  TypeScript  JavaScript  Go  Java  Kotlin  Dart"]),
    ("backend", ["FastAPI  Flask  Node.js  Express", "MongoDB  PostgreSQL  Redis  Firebase  Supabase"]),
    ("frontend", ["React  Next.js  Tailwind  Flutter  Android Studio  Figma"]),
    ("devops", ["Docker  Kubernetes  Linux  Git  GitHub Actions  Vercel"]),
]
SIGN_OFF = "echo \"let's build something that thinks\""

# ---------------------------------------------------------------- theme
W = 900
SIZE = 17
LINE = 29
BG, BAR, BORDER = "#0c1017", "#161c26", "#2a3341"
TEXT, MUTED = "#dce3ec", "#8793a3"
GREEN, BLUE, AMBER, PINK, CYAN = "#3ddc97", "#6cb6ff", "#f2c14e", "#f28fad", "#5fd7d7"
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

STYLE = f"""<style>
text{{font-family:{FONT};font-size:{SIZE}px;white-space:pre}}
.cur{{animation:cur 1.1s steps(1) infinite}}
@keyframes cur{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>"""


def t(x, y, s, fill=TEXT, bold=False, extra=""):
    weight = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" fill="{fill}"{weight} {extra}>{escape(s)}</text>'


def prompt(y, cmd=""):
    return (
        f'<text x="28" y="{y}" fill="{TEXT}"><tspan fill="{GREEN}" font-weight="700">vaibhav@github</tspan>'
        f'<tspan fill="{MUTED}">:</tspan><tspan fill="{BLUE}" font-weight="700">~</tspan>'
        f'<tspan fill="{MUTED}">$ </tspan>{escape(cmd)}</text>'
    )


def window(h, body, label, extra_style=""):
    lights = "".join(
        f'<circle cx="{26 + i * 22}" cy="21" r="6.5" fill="{c}"/>' for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840"))
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
        f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>{STYLE}{extra_style}'
        f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>'
        f'<path d="M2,42 V13 A11,11 0 0 1 13,2 H{W - 13} A11,11 0 0 1 {W - 2},13 V42 Z" fill="{BAR}"/>'
        f'<line x1="2" y1="42" x2="{W - 2}" y2="42" stroke="{BORDER}"/>{lights}'
        + t(W / 2, 27, "vaibhav@github: ~", MUTED, extra='text-anchor="middle" style="font-size:14px"')
        + body + "</svg>\n"
    )


# ---------------------------------------------------------------- panels
VK = [
    "#...#.#...#",
    "#...#.#..#.",
    "#...#.#.#..",
    "#...#.##...",
    "#...#.#.#..",
    ".#.#..#..#.",
    "..#...#...#",
]


def logo(x, y, cell=20):
    """VK monogram drawn as terminal cells, shading from green to blue."""
    shades = ["#3ddc97", "#43d6a4", "#4ad0b2", "#51cac0", "#58c4cf", "#60bde0", "#6cb6ff"]
    return "".join(
        f'<rect x="{x + c * cell}" y="{y + r * cell}" width="{cell - 2}" height="{cell - 2}" rx="2" fill="{shades[r]}"/>'
        for r, row in enumerate(VK) for c, ch in enumerate(row) if ch == "#"
    )


def session():
    y = 80
    out = [prompt(y, "neofetch")]
    top = y + 22
    out.append(logo(34, top + 48))
    x = 300
    y = top + 24
    out.append(t(x, y, "Vaibhav Kumawat", GREEN, True, 'style="font-size:32px"'))
    out.append(f'<line x1="{x}" y1="{y + 15}" x2="{W - 30}" y2="{y + 15}" stroke="{BORDER}" stroke-width="2"/>')
    y += 46
    for key, value in INFO:
        out += [t(x, y, key, CYAN, True), t(x + 100, y, value)]
        y += LINE
    for i, c in enumerate(("#ff6b6b", AMBER, GREEN, CYAN, BLUE, PINK, TEXT)):
        out.append(f'<rect x="{x + i * 32}" y="{y - 10}" width="32" height="16" fill="{c}"/>')

    y += 54
    out.append(prompt(y, "git log --graph experience"))
    y += LINE + 6
    for i, (when, role, org, note) in enumerate(EXPERIENCE):
        if i < len(EXPERIENCE) - 1:
            out.append(f'<line x1="38" y1="{y - 6}" x2="38" y2="{y + LINE * 2 + 2}" stroke="{PINK}" stroke-width="2"/>')
        out.append(f'<circle cx="38" cy="{y - 6}" r="6" fill="{AMBER}"/>')
        out += [t(64, y, when, AMBER), t(240, y, role, TEXT, True)]
        out.append(
            f'<text x="240" y="{y + LINE - 3}" fill="{MUTED}"><tspan fill="{GREEN}">{escape(org)}</tspan>  {escape(note)}</text>'
        )
        y += LINE * 2 + 8

    y += 18
    out.append(prompt(y, "tree stack/"))
    y += LINE + 4
    for i, (name, rows) in enumerate(STACK):
        last = i == len(STACK) - 1
        end = y - 6 if last else y - 6 + LINE * len(rows)
        out.append(f'<path d="M38,{y - 6 - LINE + 8} V{end} M38,{y - 6} H56" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
        out.append(t(66, y, name + "/", BLUE, True))
        for row in rows:
            out.append(t(200, y, row))
            y += LINE

    y += 24
    out.append(prompt(y, "ls links/"))
    label = "Terminal profile of Vaibhav Kumawat"
    return window(y + 26, "".join(out), label)


def activity():
    return window(100, prompt(78, "./activity --live"), "Live GitHub activity")


def sign_off():
    """The command types itself on a loop; without animation it is simply shown in full."""
    n, char = len(SIGN_OFF), 10.2
    x0, width = 28 + 18 * char, len(SIGN_OFF) * char
    style = (
        f"<style>.type{{animation:type 9s steps({n}) infinite}}"
        f"@keyframes type{{0%{{transform:translateX(-{width:.1f}px)}}35%,100%{{transform:none}}}}</style>"
    )
    y = 78
    # textLength pins character widths so the cover and cursor line up in every font
    body = (
        f'<defs><clipPath id="c"><rect x="{x0 - 1}" y="50" width="{W - x0 - 20}" height="40"/></clipPath></defs>'
        + f'<text x="28" y="{y}" textLength="{17 * char:.1f}" fill="{GREEN}" font-weight="700">vaibhav@github'
        f'<tspan fill="{MUTED}" font-weight="400">:</tspan><tspan fill="{BLUE}">~</tspan>'
        f'<tspan fill="{MUTED}" font-weight="400">$</tspan></text>'
        + t(x0, y, SIGN_OFF, extra=f'textLength="{width:.1f}"')
        + f'<g clip-path="url(#c)"><g class="type"><rect x="{x0 + width}" y="56" width="{W}" height="30" fill="{BG}"/>'
        f'<rect x="{x0 + width + 3}" y="62" width="10" height="20" fill="{GREEN}" class="cur"/></g></g>'
    )
    return window(108, body, "Let's build something that thinks", style)


def main():
    OUT.mkdir(exist_ok=True)
    files = {"terminal.svg": session(), "activity.svg": activity(), "sign-off.svg": sign_off()}
    for name, content in files.items():
        (OUT / name).write_text(content)
    print(f"wrote {len(files)} files to {OUT}")


if __name__ == "__main__":
    main()
