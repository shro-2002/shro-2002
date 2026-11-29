"""Technology panel with paired logo/label positions for wide and narrow profiles."""

from base64 import b64encode

from kit import ASSETS, SANS, backdrop, svg, text

GROUPS = [
    ("AI/ML", [("pytorch", "PyTorch"), ("numpy", "NumPy")]),
    ("Backend", [("python", "Python"), ("fastapi", "FastAPI")]),
    ("Data engineering", [("postgresql", "PostgreSQL"), ("mysql", "MySQL")]),
    ("Infrastructure", [("docker", "Docker"), ("githubactions", "GitHub Actions")]),
    ("AI tools", [("githubcopilot", "GitHub Copilot"), ("claude-cli", "Claude CLI"), ("claudecode", "Claude Code")]),
]


def technology_panel(c, mobile):
    w, h = (400, 425) if mobile else (840, 144)
    defs, field = backdrop(w, h, c)
    body = [field]
    for i, (group, tools) in enumerate(GROUPS):
        x, y = (15, 78 * i) if mobile else (13 + 167 * i, 0)
        body.append(text(x, y + 24, group, 20 if mobile else 16, c["text"], SANS, 650))
        if i:
            line = f"M14 {y} h372" if mobile else f"M{x - 7} 12 v106"
            body.append(f'<path d="{line}" stroke="{c["border"]}"/>')
        for j, (slug, name) in enumerate(tools):
            left = x + (178 * (j % 2) if mobile else 0)
            top = y + 35 + 36 * (j // 2) if mobile else 38 + 34 * j
            size = 30 if mobile else 25
            logo = b64encode((ASSETS / "icons" / f"{slug}.svg").read_bytes()).decode("ascii")
            body.append(f'<image x="{left}" y="{top}" width="{size}" height="{size}" '
                        f'href="data:image/svg+xml;base64,{logo}"/>')
            body.append(text(left + size + 7, top + size - 5, name, 20 if mobile else 15, c["text"]))
    desc = ". ".join(f"{group}: {', '.join(name for _, name in tools)}" for group, tools in GROUPS)
    return svg(w, h, "Technology stack", desc, "".join(body), defs)
