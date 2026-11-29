"""Responsive profile hero and project shortcut artwork."""

from content import NAME, ROLE, SPECIALTIES, STAGES
from kit import MONO, SANS, THEMES, backdrop, chamfer, label, stage_node, svg, text

TITLE = f"{NAME} — {ROLE}"
IDENTITY = f"{NAME}. {ROLE}. {' · '.join(SPECIALTIES)}."
WORKFLOW = (
    "The model proposes, code enforces policy, a person authorizes actions above risk limits, "
    "and the outcome is verified at the source."
)


def control_loop(c):
    x, first_y, gap = 778, 101, 43
    body = [chamfer(744, 22, 434, 256, c), label(766, 59, "ACTION WORKFLOW", c["cyan"], 16)]
    for i, (name, caption) in enumerate(STAGES):
        y = first_y + i * gap
        if i < len(STAGES) - 1:
            line_style = ' stroke-dasharray="3 5"' if i == 0 else ""
            body.append(
                f'<line x1="{x}" y1="{y + 12}" x2="{x}" y2="{y + gap - 12}" '
                f'stroke="{c["muted"]}" stroke-width="2"{line_style}/>'
            )
        body.extend([
            stage_node(i, x, y, c),
            text(805, y + 6, name, 16, c["text"], MONO, 600, 1.4),
            text(934, y + 6, caption, 19, c["muted"]),
        ])
    return "".join(body)


def hero_desktop(c):
    w, h = 1200, 300
    defs, field = backdrop(w, h, c)
    body = [
        field,
        chamfer(22, 22, 702, 256, c, 28),
        f'<rect x="22" y="22" width="4" height="256" fill="{c["amber"]}"/>',
        text(58, 126, NAME, 78, c["text"], SANS, 700, -2),
        text(62, 176, ROLE, 34, c["text"], SANS, 500),
        f'<line x1="62" y1="202" x2="684" y2="202" stroke="{c["border"]}"/>',
        text(62, 240, " · ".join(SPECIALTIES), 22, c["muted"]),
        control_loop(c),
    ]
    return svg(w, h, TITLE, f"{IDENTITY} {WORKFLOW}", "".join(body), defs)


def hero_mobile(c):
    w, h = 560, 256
    defs, field = backdrop(w, h, c, 16)
    body = [
        field,
        chamfer(16, 16, 528, 224, c, 22),
        f'<rect x="16" y="16" width="4" height="224" fill="{c["amber"]}"/>',
        text(40, 85, NAME, 57, c["text"], SANS, 700, -1.5),
        text(43, 127, ROLE, 30, c["text"], SANS, 500),
        f'<line x1="43" y1="151" x2="517" y2="151" stroke="{c["border"]}"/>',
        text(43, 186, SPECIALTIES[0], 24, c["muted"]),
        text(43, 216, SPECIALTIES[1], 24, c["muted"]),
    ]
    return svg(w, h, TITLE, IDENTITY, "".join(body), defs)


def shortcut(p):
    """Clickable project chip with one variant for both themes."""
    c = THEMES["dark"]
    col = c[p["accent"]]
    w, h = 340, 76
    body = "".join([
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{c["panel"]}" stroke="{col}" '
        f'stroke-opacity="0.55"/>',
        f'<rect x="0.5" y="14" width="4" height="{h - 28}" rx="2" fill="{col}"/>',
        text(24, 34, p["num"], 17, col, MONO, 600),
        text(58, 35, p["name"], 25, c["text"], SANS, 700),
        text(58, 60, f"{p['status']}  ·  REPOSITORY ↗", 14, c["muted"], MONO, 500, 1.2),
    ])
    return svg(w, h, f"{p['name']} repository", f"Open the {p['name']} repository on GitHub.", body)
