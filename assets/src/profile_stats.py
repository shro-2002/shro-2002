"""Render public GitHub repository totals and contribution-calendar statistics."""

from collections import Counter
from datetime import date, datetime, timedelta, timezone

from activity_data import LOGIN, graphql
from kit import ASSETS, SANS, THEMES, backdrop, svg, text

REPOS = """
query($login: String!, $after: String) {
  user(login:$login) {
    createdAt followers { totalCount }
    repositories(first:50, after:$after, privacy:PUBLIC, ownerAffiliations:[OWNER]) {
      pageInfo { hasNextPage endCursor }
      nodes { isFork stargazerCount languages(first:100) {
        pageInfo { hasNextPage } edges { size node { name } }
      } }
    }
  }
}"""
CALENDAR = """
query($login:String!, $from:DateTime!, $to:DateTime!) {
  user(login:$login) { contributionsCollection(from:$from,to:$to) {
    contributionCalendar { weeks { contributionDays { date contributionCount } } }
  } }
}"""


def collect(now):
    repos, languages, cursor = [], Counter(), None
    while True:
        user = graphql(REPOS, {"login": LOGIN, "after": cursor})["user"]
        page = user["repositories"]
        repos.extend(page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    for repo in repos:
        if repo["isFork"]:
            continue
        data = repo["languages"]
        if data["pageInfo"]["hasNextPage"]:
            raise ValueError("Incomplete language breakdown")
        for edge in data["edges"]:
            languages[edge["node"]["name"]] += edge["size"]

    today = now.date()
    first = date.fromisoformat(user["createdAt"][:10])
    days = {}
    for year in range(first.year, today.year + 1):
        start = max(first, date(year, 1, 1))
        end = min(today, date(year, 12, 31))
        result = graphql(CALENDAR, {"login": LOGIN, "from": f"{start}T00:00:00Z",
                                    "to": now.isoformat() if end == today else f"{end}T23:59:59Z"})
        weeks = result["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        for week in weeks:
            for day in week["contributionDays"]:
                key = date.fromisoformat(day["date"])
                if start <= key <= end:
                    days[key] = day["contributionCount"]
    if len(days) != (today - first).days + 1:
        raise ValueError("Incomplete contribution calendar")
    counts = [days[day] for day in sorted(days)]
    current, longest = streaks(counts)
    metrics = [("Public repos", len(repos)), ("Followers", user["followers"]["totalCount"]),
               ("Total stars", sum(r["stargazerCount"] for r in repos)),
               ("Contributions¹", sum(counts[-365:])), ("Current streak", f"{current}d"),
               ("Longest streak", f"{longest}d")]
    return metrics, languages, days


def streaks(counts):
    """Count consecutive active days; today's unfinished day has a grace period."""
    run = longest = 0
    for count in counts[:-1] if counts and counts[-1] == 0 else counts:
        run = run + 1 if count else 0
        longest = max(longest, run)
    return run, longest


def panel(metrics, languages, days, theme, mobile):
    w, h = (400, 512) if mobile else (840, 334)
    c = THEMES[theme]
    defs, field = backdrop(w, h, c)
    body = [field]
    cols = 3 if mobile else 6
    for i, (label, value) in enumerate(metrics):
        x = 16 + i % cols * ((w - 20) // cols)
        y = 29 + i // cols * 67
        body += [text(x, y, label, 17 if mobile else 15, c["muted"]),
                 text(x, y + 31, str(value), 28, c["text"], SANS, 650)]
    y = 172 if mobile else 96
    body.append(text(16, y, "Most-used languages", 21, c["text"], SANS, 650))
    for i, (name, size) in enumerate(languages.most_common(3)):
        share = size / languages.total()
        x = 16 if mobile else 16 + 270 * i
        row = y + 31 + (32 * i if mobile else 0)
        body += [text(x, row, f"{name}  {share:.1%}", 18, c["muted"]),
                 f'<rect x="{x}" y="{row + 5}" width="{(340 if mobile else 233)*share:.2f}" '
                 f'height="3" rx="1.5" fill="{c["cyan"]}"/>']
    end = max(days)
    start = end - timedelta(days=364)
    sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    y = 320 if mobile else 183
    body.append(text(16, y, "Contribution calendar", 21, c["text"], SANS, 650))
    pitch = (w - 32) / ((end - sunday).days // 7 + 1)
    row_gap = 12 if mobile else 13
    colors = (["#e2e6e9", "#9ad8ce", "#60b6ac", "#248b86", "#096664"] if theme == "light"
              else ["#222c37", "#175151", "#227975", "#39aaa2", "#67ded2"])
    for day, count in sorted(days.items()):
        if day < start:
            continue
        col, row = divmod((day - sunday).days, 7)
        level = sum(count >= limit for limit in (1, 3, 7, 12))
        body.append(f'<rect x="{16 + col * pitch:.1f}" y="{y+14+row*row_gap}" width="{pitch-1.6:.1f}" '
                    f'height="{row_gap-2}" rx="1.4" fill="{colors[level]}"><title>{day}: {count}</title></rect>')
    bottom = y + 7 * row_gap + 36
    body += [text(16, bottom, str(start), 17, c["muted"]),
             text(w-16, bottom, str(end), 17, c["muted"], anchor="end")]
    return svg(w, h, "GitHub statistics", ", ".join(f"{k}: {v}" for k,v in metrics),
               "".join(body), defs)


if __name__ == "__main__":
    metrics, languages, days = collect(datetime.now(timezone.utc))
    folder = ASSETS / "stats"
    folder.mkdir(exist_ok=True)
    for theme in THEMES:
        for mobile in (False, True):
            suffix = "-mobile" if mobile else ""
            (folder / f"profile{suffix}-{theme}.svg").write_text(panel(metrics, languages, days, theme, mobile))
