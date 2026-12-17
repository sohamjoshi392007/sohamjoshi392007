import os, re, json, random, urllib.request

# Press Start 2P letter shapes, so no font has to load
D = {'u': 1000, 'g': {'!': 'M250 375V1000H625V625H500V375ZM250 125V250H500V125Z', '+': 'M375 250V500H125V625H375V875H625V625H875V500H625V250Z', ',': 'M125 0V125H250V375H500V125H375V0Z', '0': 'M250 125V250H125V375H0V750H125V875H250V1000H625V875H750V750H875V375H750V250H625V125ZM375 250H625V750H500V875H250V375H375Z', '1': 'M125 125V250H375V750H250V875H375V1000H625V250H875V125Z', '2': 'M0 125V375H125V500H250V625H500V750H625V875H250V750H0V875H125V1000H750V875H875V625H750V500H625V375H375V250H875V125Z', '3': 'M125 125V250H0V375H250V250H625V500H250V625H375V750H500V875H125V1000H875V875H750V750H625V625H750V500H875V250H750V125Z', '4': 'M500 125V375H0V625H125V750H250V875H375V1000H750V500H875V375H750V125ZM250 500H500V750H375V625H250Z', '5': 'M125 125V250H0V375H250V250H625V625H0V1000H750V875H250V750H750V625H875V250H750V125Z', '6': 'M125 125V250H0V750H125V875H250V1000H750V875H375V750H250V625H750V500H875V250H750V125ZM250 250H625V500H250Z', '7': 'M250 125V500H375V625H500V750H625V875H250V750H0V1000H875V750H750V625H625V500H500V125Z', '8': 'M125 125V250H0V500H125V625H0V875H125V1000H625V875H750V625H625V500H875V250H750V125ZM375 625H625V875H250V750H375ZM125 250H625V375H375V500H125Z', '9': 'M125 125V250H500V375H625V500H125V625H0V875H125V1000H750V875H875V375H750V250H625V125ZM250 625H625V875H250Z', ':': 'M250 625V875H500V625ZM250 250V500H500V250Z', 'A': 'M0 125V750H125V875H250V1000H625V875H750V750H875V125H625V375H250V125ZM250 500H625V750H500V875H375V750H250Z', 'B': 'M0 125V1000H750V875H875V625H750V500H875V250H750V125ZM250 625H625V875H250ZM250 250H625V500H250Z', 'C': 'M250 125V250H125V375H0V750H125V875H250V1000H750V875H875V750H625V875H375V750H250V375H375V250H625V375H875V250H750V125Z', 'D': 'M0 125V1000H625V875H750V750H875V375H750V250H625V125ZM250 250H500V375H625V750H500V875H250Z', 'E': 'M0 125V1000H875V875H250V625H750V500H250V250H875V125Z', 'G': 'M250 125V250H125V375H0V750H125V875H250V1000H875V875H375V750H250V375H375V250H625V500H500V625H875V125Z', 'H': 'M0 125V1000H250V625H625V1000H875V125H625V500H250V125Z', 'I': 'M125 125V250H375V875H125V1000H875V875H625V250H875V125Z', 'L': 'M125 125V1000H375V250H875V125Z', 'M': 'M0 125V1000H250V875H375V750H500V875H625V1000H875V125H625V625H500V375H375V625H250V125Z', 'N': 'M0 125V1000H250V875H375V750H500V625H625V1000H875V125H625V375H500V500H375V625H250V125Z', 'O': 'M125 125V250H0V875H125V1000H750V875H875V250H750V125ZM250 250H625V875H250Z', 'R': 'M0 125V1000H750V875H875V500H625V375H750V250H875V125H500V250H375V375H250V125ZM250 500H500V625H625V875H250Z', 'S': 'M125 125V250H0V375H250V250H625V500H125V625H0V875H125V1000H750V875H875V750H625V875H250V625H750V500H875V250H750V125Z', 'T': 'M375 125V875H125V1000H875V875H625V125Z', 'U': 'M125 125V250H0V1000H250V250H625V1000H875V250H750V125Z', 'V': 'M375 125V250H250V375H125V500H0V1000H250V625H375V500H500V625H625V1000H875V500H750V375H625V250H500V125Z', 'Y': 'M375 125V500H250V625H125V1000H375V625H625V1000H875V625H750V500H625V125Z', 'a': 'M125 125V250H0V375H125V500H625V625H125V750H750V625H875V125ZM250 250H625V375H250Z', 'b': 'M125 125V250H0V1000H250V750H750V625H875V250H750V125ZM250 250H625V625H250Z', 'c': 'M125 125V250H0V625H125V750H875V625H250V250H875V125Z', 'e': 'M125 125V250H0V625H125V750H750V625H875V375H250V250H750V125ZM250 500H625V625H250Z', 'h': 'M0 125V1000H250V750H750V625H875V125H625V625H250V125Z', 'i': 'M375 875V1000H625V875ZM125 125V250H375V625H250V750H625V250H875V125Z', 'l': 'M125 125V250H375V875H250V1000H625V250H875V125Z', 'n': 'M0 125V750H750V625H875V125H625V625H250V125Z', 'o': 'M125 125V250H0V625H125V750H750V625H875V250H750V125ZM250 250H625V625H250Z', 'r': 'M375 625H500V500H375V125H125V750H375ZM875 750V625H500V750Z', 's': 'M0 125V250H625V375H125V500H0V625H125V750H750V625H250V500H750V375H875V250H750V125Z', 't': 'M375 125V625H125V750H375V1000H625V750H875V625H625V125Z', 'u': 'M125 125V250H0V750H250V250H625V750H875V125Z', 'v': 'M375 125V250H250V375H125V750H375V375H625V750H875V375H750V250H625V125Z', 'y': 'M125 0V125H625V250H125V375H0V750H250V375H625V750H875V125H750V0Z'}}
def defs():
    return '<defs>' + ''.join(f'<path id="u{ord(c)}" d="{d}"/>' for c, d in D['g'].items()) + '</defs>'
def pt(x, y, s, size, fill, anchor=0, inner=''):
    x -= anchor * len(s) * size
    u = D['u']
    uses = ''.join(f'<use href="#u{ord(c)}" x="{i * u}"/>' for i, c in enumerate(s) if c in D['g'])
    return f'<g fill="{fill}">{inner}<g transform="translate({x} {y}) scale({size / u} {-size / u})">{uses}</g></g>'

USER = os.getenv('GITHUB_USERNAME', 'sohamjoshi392007')

def fetch():
    token = os.getenv('GITHUB_TOKEN')
    if token:
        q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount contributionLevel weekday}}}}}}'
        req = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': q, 'variables': {'u': USER}}).encode(), {'Authorization': 'bearer ' + token})
        cal = json.load(urllib.request.urlopen(req))['data']['user']['contributionsCollection']['contributionCalendar']
        lv = ['NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE']
        return [(w, d['weekday'], d['contributionCount'], lv.index(d['contributionLevel'])) for w, wk in enumerate(cal['weeks']) for d in wk['contributionDays']]
    h = urllib.request.urlopen(f'https://github.com/users/{USER}/contributions').read().decode()
    counts = {i: 0 if n == 'No' else int(n.replace(',', '')) for i, n in re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>\s*([\d,]+|No) contribution', h)}
    cells = []
    for tag in re.findall(r'<td[^>]*data-date=[^>]*>', h):
        cid = re.search(r'id="(contribution-day-component-(\d+)-(\d+))"', tag)
        cells.append((int(cid[3]), int(cid[2]), counts.get(cid[1], 0), int(re.search(r'data-level="(\d)"', tag)[1])))
    return cells

cells = fetch()
total = sum(c[2] for c in cells)
COL = ['#1f262e', '#0e4429', '#006d32', '#26a641', '#39d353']
pos = lambda w, d: (26 + w * 22, 112 + d * 22)
best = {}
for c in cells:
    if c[2] and (c[0] not in best or c[2] > best[c[0]][2]):
        best[c[0]] = c
targets = list(best.values())
random.seed(total)
random.shuffle(targets)
targets = targets[:30]
STEP = .8
T = max(len(targets) * STEP + 3, 8)
k = lambda t: f'{t / T:.4f}'

def anim(attr, vals, times, mode='linear'):
    return f'<animate attributeName="{attr}" values="{";".join(map(str, vals))}" keyTimes="{";".join(times)}" calcMode="{mode}" dur="{T:.1f}s" repeatCount="indefinite"/>'

def move(kind, vals, times):
    return f'<animateTransform attributeName="transform" type="{kind}" values="{";".join(vals)}" keyTimes="{";".join(times)}" dur="{T:.1f}s" repeatCount="indefinite"/>'

def show(a, b):
    if a <= 0:
        return anim('opacity', [1, 0], ['0', k(b)], 'discrete')
    return anim('opacity', [0, 1, 0], ['0', k(a), k(b)], 'discrete')

def text(x, y, s, size=20, fill='#fff', extra='', inner=''):
    anchor = .5 if 'middle' in extra else 1 if '"end"' in extra else 0
    out = pt(x, y, s, size, fill, anchor, inner)
    return f'<g opacity="0">{inner}{pt(x, y, s, size, fill, anchor)}</g>' if 'opacity="0"' in extra else out

hits = {}
ship = ['600 0']
st = ['0']
fx = ''
score = 0
marks = [(0, 0)]
for i, (w, d, n, level) in enumerate(targets):
    t = i * STEP
    x, y = pos(w, d)
    cx, cy = x + 9, y + 9
    fire, hit = t + .45, t + .65
    ship += [f'{cx} 0', f'{cx} 0']
    st += [k(fire), k(t + STEP)]
    hits[(w, d)] = hit
    col = ['#56d4ff', '#6dff8f'][i % 2]
    fx += f'<rect x="{cx - 3}" width="6" height="24" rx="3" fill="{col}" opacity="0">{show(fire, hit)}{anim("y", [310, 310, cy, cy], ["0", k(fire), k(hit), "1"])}</rect>'
    parts = ''.join(f'<rect x="{dx - 3}" y="{dy - 3}" width="6" height="6" fill="#8dffa5"/>' for dx, dy in [(14, 0), (-14, 0), (0, 14), (0, -14), (10, 10), (-10, 10), (10, -10), (-10, -10)])
    fx += f'<g transform="translate({cx} {cy})"><g opacity="0">{show(hit, hit + .4)}<g>{move("scale", [".3", ".3", "2", "2"], ["0", k(hit), k(hit + .4), "1"])}{parts}</g></g></g>'
    fx += text(cx, cy - 16, 'COMMIT!' if i % 3 == 0 else f'+{n}', 11, '#8dffa5', 'text-anchor="middle" opacity="0"', show(hit, hit + .7))
    score += n * 100
    marks.append((hit, score))
ship.append(ship[-1] if targets else '600 0')
st.append('1')

grid = ''
for w, d, n, level in cells:
    x, y = pos(w, d)
    a = anim('fill', [COL[level], COL[0], COL[level]], ['0', k(hits[(w, d)]), k(T - 1)], 'discrete') if (w, d) in hits else ''
    grid += f'<rect x="{x}" y="{y}" width="18" height="18" rx="4" fill="{COL[level]}">{a}</rect>'

board = ''
for i, (a, v) in enumerate(marks):
    b = marks[i + 1][0] if i + 1 < len(marks) else T
    board += text(128, 36, f'{v:,}', 16, extra='' if i == 0 else 'opacity="0"', inner=show(a, b) if len(marks) > 1 else '')

# original pixel spaceship
px = ['....X....', '...XXX...', '...XOX...', '..XXXXX..', 'X.XXXXX.X', 'XXXXXXXXX', 'XX.X.X.XX', '...F.F...']
craft = ''.join(f'<rect x="{c * 7 - 31}" y="{r * 7 + 312}" width="7" height="7" fill="{dict(X="#a371f7", O="#fff", F="#ffb347")[ch]}"/>' for r, row in enumerate(px) for c, ch in enumerate(row) if ch != '.')

svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 390" width="1200" height="390"><rect width="1200" height="390" rx="14" fill="#0d1117"/>{defs()}<path d="M0 56H1200" stroke="#30363d" stroke-width="2"/>'
svg += text(24, 36, 'SCORE:', 16, '#8b949e') + board + text(400, 36, 'CONTRIBUTIONS:', 16, '#8b949e') + text(636, 36, f'{total:,}', 16) + text(900, 36, 'LEVEL:', 16, '#8b949e') + text(1004, 36, 'GITHUB' if targets else 'IDLE', 16)
svg += '<rect x="1130" y="20" width="52" height="18" fill="none" stroke="#8b949e" stroke-width="2"/><rect x="1133" y="23" width="34" height="12" fill="#3fb950"/>'
svg += text(26, 88, 'Contribution activity', 14) + text(1174, 88, 'Contributions in the last year', 11, '#8b949e', 'text-anchor="end"')
svg += '<rect x="14" y="100" width="1172" height="176" rx="10" fill="none" stroke="#30363d" stroke-width="2"/>' + grid + fx
if targets:
    svg += text(600, 196, 'STAGE CLEAR!', 26, '#FFD84D', 'text-anchor="middle" opacity="0"', show(T - 2.2, T - 1))
else:
    svg += '<rect x="300" y="142" width="600" height="92" rx="8" fill="#0d1117" stroke="#30363d" stroke-width="2"/>' + text(600, 180, 'NO CONTRIBUTIONS YET!', 20, '#fff', 'text-anchor="middle"')
    svg += '<g><animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1.4s" repeatCount="indefinite"/>' + text(600, 214, 'INSERT 1st COMMIT TO START', 13, '#e3b341', 'text-anchor="middle"') + '</g>'
svg += f'<g transform="translate(600 0)">{move("translate", ship, st) if targets else ""}{craft}</g></svg>'
open('github-contribution-shooter.svg', 'w').write(svg)
print('cells', len(cells), 'total', total, 'targets', len(targets))
