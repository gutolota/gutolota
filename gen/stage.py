"""Mega Man X-style run over the GitHub contribution calendar (original pixel art)."""
import json, os, sys, urllib.request

Q = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{contributionCount date weekday}}}}}}"""
C, PAD, DUR = 11, 14, 20
BLUE, CYAN, DARK = "#1e6fff", "#58d8ff", "#0d1117"
LV = ["#16304f", "#1e6fff", "#58d8ff", "#b4f0ff"]


def fetch(user, token):
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": Q, "variables": {"u": user}}).encode(),
        headers={"Authorization": f"bearer {token}"})
    return json.load(urllib.request.urlopen(req))


def weeks_to_grid(data):
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(c, d["weekday"], d["contributionCount"])
            for c, w in enumerate(weeks) for d in w["contributionDays"]]


def _lvl(n):
    return 0 if n == 0 else 1 if n < 3 else 2 if n < 6 else 3


def _kt(*ts):
    return ";".join(f"{min(max(t, 0), 1):.4f}" for t in ts)


def render_svg(grid, total):
    """Yellow buster 'lemon' shots fly in and blast each contribution block."""
    cols = max(c for c, _, _ in grid) + 1
    w, h = PAD * 2 + cols * C, PAD * 2 + 7 * C + 24
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect width="{w}" height="{h}" rx="8" fill="{DARK}"/>']
    shots = []
    for c, r, n in grid:
        x, y = PAD + c * C, PAD + r * C
        if not n:
            out.append(f'<rect x="{x}" y="{y}" width="9" height="9" rx="2" fill="{LV[0]}"/>')
            continue
        k = 0.14 + 0.80 * (c + r / 7) / cols  # hit moment, sweeps left to right
        x0 = PAD - 12
        a, b = k - 0.12 * (x - x0) / w, k  # constant speed from the left edge
        out.append(f'<rect class="blk" x="{x}" y="{y}" width="9" height="9" rx="2" fill="{LV[_lvl(n)]}">'
                   f'<animate attributeName="fill" values="{LV[_lvl(n)]};{LV[_lvl(n)]};#ffffff;{LV[0]};{LV[0]}" '
                   f'keyTimes="0;{_kt(b, b + .004, b + .02)};1" dur="{DUR}s" repeatCount="indefinite"/></rect>')
        cy = y + 4.5
        shots.append(f'<ellipse class="shot" cx="0" cy="{cy}" rx="3.6" ry="2.4" fill="#ffe14d" stroke="#fff6b0" stroke-width=".8" opacity="0">'
                     f'<animate attributeName="cx" values="{x0};{x0};{x+4};{x+4}" keyTimes="0;{_kt(a, b)};1" dur="{DUR}s" repeatCount="indefinite"/>'
                     f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{_kt(a, a + .001, b, b + .001)};1" dur="{DUR}s" repeatCount="indefinite"/></ellipse>'
                     f'<circle cx="{x+4.5}" cy="{cy}" r="0" fill="#ffd23f" stroke="#ffffff" stroke-width="1" opacity=".9">'
                     f'<animate attributeName="r" values="0;0;8;0;0" keyTimes="0;{_kt(b, b + .008, b + .016)};1" dur="{DUR}s" repeatCount="indefinite"/></circle>')
    out += shots
    out.append(f'<text x="{PAD}" y="{h-8}" fill="{CYAN}" font-family="monospace" font-size="11">'
               f'STAGE CLEAR: {total} contributions this year. READY?</text></svg>')
    return "".join(out)


if __name__ == "__main__":
    data = fetch(sys.argv[1], os.environ["GITHUB_TOKEN"])
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    os.makedirs("dist", exist_ok=True)
    with open("dist/stage.svg", "w") as f:
        f.write(render_svg(weeks_to_grid(data), cal["totalContributions"]))
