"""Static SVGs: stage-select slots, press start, hearts, banner. Original art only."""
import os

BG, FR, CY, BL, RED = "#0d1117", "#3a4a6b", "#58d8ff", "#1e6fff", "#e83b3b"
ICONS = {  # 8x8 pixel icons, original
 "link":  ["BBBBBBBB","B......B","B.C.CC.B","B.C.C.CB","B.C.C.CB","B.C.C.CB","B......B","BBBBBBBB"],
 "cv":    [".BBBBB..",".B...BB.",".B.CC.B.",".B....B.",".B.CC.B.",".B....B.",".B.CC.B.",".BBBBBB."],
 "owl":   [".B....B.","BBBBBBBB","BCCBBCCB","BCKBBKCB","BBBRRBBB",".BBBBBB.",".BBBBBB.","..B..B.."],
 "book":  ["BBBBBBBB","BCCCCCCB","B.C..C.B","BCCCCCCB","BC.CC.CB","BCCCCCCB","BC..C..B","BBBBBBBB"],
 "brain": ["..BBBB..",".BCBBCB.","BCBCCBCB","BBCBBCBB","BCBCCBCB",".BCBBCB.","..BBBB..","...BB..."],
 "tape":  ["BBBBBBBB","B.C..C.B","BCCCCCCB","BC.CC.CB","BCCCCCCB","B.C..C.B","BBBBBBBB","........"],
 "web":   ["C..C..C.",".C.C.C..","..CCC...","CCCKCCC.","..CCC...",".C.C.C..","C..C..C.","........"],
 "licour": ["CCCCCCCC",".C..Y.C.",".CBBBBC.","..CBBC..","...CC...","...CC...","...CC...",".CCCCCC."],
 "tri":   ["...YY...","..YYYY..",".Y....Y.","YYYYYYYY","YY.YY.YY","Y..YY..Y","YYYYYYYY","........"],
}
COL = {"B": BL, "C": CY, "K": "#ffffff", "R": RED, "Y": "#f5c542"}
SLOTS = [("LINKED MAVERICK", "link", "LinkedIn"), ("LATTES LANCER", "cv", "Lattes CV"),
         ("ORCID OWL", "owl", "ORCID"), ("VATICAN BENCH", "book", "MT benchmark"),
         ("OBSIDIAN BRAIN", "brain", "agent skills"), ("TURING PLAYGROUND", "tape", "teaching ToC"),
         ("WEB-HEAD COMPLEXITY", "web", "complexity eval"), ("LICOUR", "licour", "Windows games on macOS")]
SKILLS = [("Python", 5), ("PyTorch / HF", 5), ("NLP / LLM eval", 5), ("LaTeX", 5),
          ("C / C++", 4), ("Graphs / KG", 4), ("CUDA / Slurm", 3)]


def icon(name, x, y, s):
    return "".join(f'<rect x="{x+i*s}" y="{y+j*s}" width="{s}" height="{s}" fill="{COL[p]}"/>'
                   for j, r in enumerate(ICONS[name]) for i, p in enumerate(r) if p != ".")


def frame(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="6" fill="{BG}" stroke="{FR}" stroke-width="4"/>'
            f'<rect x="8" y="8" width="{w-16}" height="{h-16}" rx="4" fill="none" stroke="{BL}" stroke-width="1"/>'
            f'{body}</svg>')


def slot(name, ic, sub):
    t = (f'<text x="150" y="128" fill="{CY}" font-family="monospace" font-size="15" font-weight="bold" '
         f'text-anchor="middle">{name}</text>'
         f'<text x="150" y="146" fill="#8b9bb4" font-family="monospace" font-size="11" text-anchor="middle">{sub}</text>')
    hover = (f'<rect x="12" y="12" width="276" height="96" fill="{CY}" opacity="0">'
             f'<animate attributeName="opacity" values="0;0.08;0" dur="2.5s" repeatCount="indefinite"/></rect>')
    return frame(300, 160, hover + icon(ic, 114, 22, 9) + t)


def press_start():
    body = (f'<text x="150" y="62" fill="{BL}" font-family="monospace" font-size="20" font-weight="bold" text-anchor="middle">GUSTAVO</text>'
            f'<text x="150" y="86" fill="#8b9bb4" font-family="monospace" font-size="11" text-anchor="middle">PhD · NLP · GRAPHS · HPC</text>'
            f'<text x="150" y="124" fill="{CY}" font-family="monospace" font-size="16" text-anchor="middle">PRESS START'
            f'<animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></text>')
    return frame(300, 160, body)


def heart(x, y, full):
    px = [".RR.RR.", "RRRRRRR", "RRRRRRR", ".RRRRR.", "..RRR..", "...R..."]
    c = RED if full else "#30363d"
    return "".join(f'<rect x="{x+i*2}" y="{y+j*2}" width="2" height="2" fill="{c}"/>'
                   for j, r in enumerate(px) for i, p in enumerate(r) if p == "R")


def hearts():
    w, h = 620, 40 + 30 * len(SKILLS)
    b = f'<text x="24" y="32" fill="{CY}" font-family="monospace" font-size="14" font-weight="bold">LIFE ENERGY</text>'
    for k, (n, lv) in enumerate(SKILLS):
        y = 50 + 30 * k
        b += f'<text x="24" y="{y+11}" fill="#c9d1d9" font-family="monospace" font-size="13">{n}</text>'
        b += "".join(heart(220 + i * 20, y, i < lv) for i in range(5))
        b += "".join(f'<rect x="{350+i*12}" y="{y}" width="9" height="12" fill="{CY if i < lv*4 else "#30363d"}"/>' for i in range(20))
    return frame(w, h, b)


def banner():
    body = (f'<text x="40" y="70" fill="{BL}" font-family="monospace" font-size="34" font-weight="bold">GUSTAVO TAMIOSSO</text>'
            f'<text x="40" y="100" fill="{CY}" font-family="monospace" font-size="14">PhD student @ UFRGS · NLP researcher · graphs &amp; HPC</text>'
            f'<text x="40" y="124" fill="#8b9bb4" font-family="monospace" font-size="12">&gt; WARNING! A NEW CHALLENGER HAS ENTERED GITHUB'
            f'<animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/></text>'
            + icon("web", 760, 30, 10) + icon("tri", 860, 30, 10))
    return frame(960, 150, body)


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    for i, s in enumerate(SLOTS, 1):
        key = "licour" if s[1] == "licour" else str(i)
        open(f"assets/slot-{key}.svg", "w").write(slot(*s))
    open("assets/press-start.svg", "w").write(press_start())
    open("assets/hearts.svg", "w").write(hearts())
    open("assets/banner.svg", "w").write(banner())
