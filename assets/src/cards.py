"""Compact project headers. Evidence and links stay selectable in README.md."""

from content import PROJECTS
from kit import MONO, SANS, backdrop, screenshot, svg, text

# A separate status line keeps the project scope legible on narrow screens.
SCOPES = {"payops": "PayPal sandbox", "agentdoor": "Live MCP demo", "disputedesk": "Mock payment gateway"}


def interval_plot(x, y, w, h, c):
    """RewardShield E04/E05: held-out LoRA difference in percentage points."""
    def position(value):
        return x + 8 + (value + 5) / 8 * (w - 16)

    mid = y + h * 0.47
    zero = position(0)
    left, right = position(-4.22), position(1.85)
    return "".join([
        f'<path d="M{zero} {y + 2} V{y + h - 2}" stroke="{c["muted"]}" stroke-dasharray="3 4"/>',
        f'<path d="M{left} {mid} H{right} M{left} {mid - 6} v12 M{right} {mid - 6} v12" '
        f'stroke="{c["cyan"]}" stroke-width="3"/>',
        f'<circle cx="{position(-1.06)}" cy="{mid}" r="6" fill="{c["cyan"]}"/>',
        text(zero + 5, y + 13, "0", 18, c["muted"]),
        text(x + w / 2, y + h - 2, "95% CI" if w < 160 else "LoRA accuracy difference · 95% CI", 18, c["text"], MONO, anchor="middle"),
    ])


def project_card(name, scope, shot, accent, c, mobile):
    w, h = (400, 104) if mobile else (840, 110)
    left = 16 if mobile else 30
    preview_x = 257 if mobile else 486
    preview_w = w - preview_x - 10
    defs, field = backdrop(w, h, c, 10)
    body = [
        field,
        f'<path d="M2 11 V{h - 11}" stroke="{c[accent]}" stroke-width="4"/>',
        text(left, 48 if mobile else 53, name, 26 if mobile else 35, c["text"], SANS, 700, -0.6),
        text(left, 77 if mobile else 82, scope, 20 if mobile else 18, c["muted"]),
    ]
    if shot:
        body.append(screenshot(shot, preview_x, 8, preview_w, h - 16, c))
    else:
        body.append(interval_plot(preview_x, 12, preview_w, h - 24, c))
    return svg(w, h, name, scope, "".join(body), defs)


def card_outputs(theme, c):
    entries = [("rewardshield", "RewardShield", "LLM evaluation research", None, "cyan"),
               ("engineering-lab", "Engineering Lab", "Live portfolio monitoring",
                "projects/engineering-lab.jpg", "amber")]
    entries.extend((p["slug"], p["name"], SCOPES[p["slug"]], p["shot"], p["accent"]) for p in PROJECTS)
    for slug, name, scope, shot, accent in entries:
        for mobile, suffix in [(False, ""), (True, "-mobile")]:
            yield (f"cards/{slug}{suffix}-{theme}.svg", project_card(name, scope, shot, accent, c, mobile))
