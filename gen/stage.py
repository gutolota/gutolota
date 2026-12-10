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


def _player():
    px = ["..BBBB..", ".BCCCCB.", ".BCKKCB.", "..BBBB..",
          ".BBBBBBB", "BBBBBBCC", ".BB..BB.", "BB....BB"]
    col = {"B": BLUE, "C": CYAN, "K": "#ffffff"}
    return "".join(f'<rect x="{x*2.5}" y="{y*2.5}" width="2.5" height="2.5" fill="{col[p]}"/>'
                   for y, r in enumerate(px) for x, p in enumerate(r) if p != ".")


def render_svg(grid, total):
    cols = max(c for c, _, _ in grid) + 1
    w, h = PAD * 2 + cols * C, PAD * 2 + 7 * C + 24
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect width="{w}" height="{h}" rx="8" fill="{DARK}"/>']
    for c, r, n in grid:
        x, y = PAD + c * C, PAD + r * C
        if n:
            k = c / cols
            out.append(f'<rect class="blk" x="{x}" y="{y}" width="9" height="9" rx="2" fill="{LV[_lvl(n)]}">'
                       f'<animate attributeName="opacity" values="1;1;0.12;0.12" '
                       f'keyTimes="0;{k:.3f};{min(k+0.01,1):.3f};1" dur="{DUR}s" repeatCount="indefinite"/></rect>')
        else:
            out.append(f'<rect x="{x}" y="{y}" width="9" height="9" rx="2" fill="{LV[0]}"/>')
    out.append(f'<g id="x"><animateTransform attributeName="transform" type="translate" '
               f'values="{PAD-24} {PAD+3*C-6};{w-PAD} {PAD+3*C-6}" dur="{DUR}s" repeatCount="indefinite"/>'
               f'{_player()}<circle cx="25" cy="13" r="3" fill="{CYAN}">'
               f'<animate attributeName="opacity" values="1;0;1" dur="0.4s" repeatCount="indefinite"/></circle></g>')
    out.append(f'<text x="{PAD}" y="{h-8}" fill="{CYAN}" font-family="monospace" font-size="11">'
               f'STAGE CLEAR: {total} contributions this year. READY?</text></svg>')
    return "".join(out)


if __name__ == "__main__":
    data = fetch(sys.argv[1], os.environ["GITHUB_TOKEN"])
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    os.makedirs("dist", exist_ok=True)
    with open("dist/stage.svg", "w") as f:
        f.write(render_svg(weeks_to_grid(data), cal["totalContributions"]))
