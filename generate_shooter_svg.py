import os
import json
import random
import urllib.request

GITHUB_USERNAME = os.environ.get("GITHUB_USERNAME", "sohamjoshi392007")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

def fetch_github_contributions(username, token):
    """Fetches real yearly contribution count & daily levels via GitHub GraphQL API."""
    if not token:
        return 172, [random.choices([0, 1, 2, 3, 4], weights=[20, 25, 25, 20, 10])[0] for _ in range(120)]

    query = """
    query($userName:String!) {
      user(login: $userName){
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                contributionCount
                contributionLevel
              }
            }
          }
        }
      }
    }
    """
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"userName": username}}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "GitHub-Contribution-Shooter"
        }
    )
    with urllib.request.urlopen(req) as response:
        res = json.loads(response.read().decode("utf-8"))

    cal = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    total = cal["totalContributions"]
    level_map = {
        "NONE": 0,
        "FIRST_QUARTILE": 1,
        "SECOND_QUARTILE": 2,
        "THIRD_QUARTILE": 3,
        "FOURTH_QUARTILE": 4
    }
    days = [
        level_map.get(day["contributionLevel"], 0)
        for week in cal["weeks"]
        for day in week["contributionDays"]
    ]
    return total, days[-120:]


def build_svg(total_contributions, cell_levels, output_file="github-contribution-shooter.svg"):
    width, height = 850, 360
    cols, rows = 20, 6
    cell_size, cell_gap = 24, 6
    grid_w = cols * (cell_size + cell_gap) - cell_gap
    grid_h = rows * (cell_size + cell_gap) - cell_gap
    start_x = (width - grid_w) // 2
    start_y = 105
    colors = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]

    # CASE 1: 0 CONTRIBUTIONS MODE
    if total_contributions == 0:
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%">
  <defs>
    <style>
      .bg {{ fill: #0d1117; }}
      .header-bar {{ fill: #161b22; stroke: #30363d; stroke-width: 1.5; }}
      .board-box {{ fill: #0d1117; stroke: #21262d; stroke-width: 2; rx: 8px; }}
      .arcade-text {{ font-family: 'Courier New', monospace; font-size: 15px; fill: #8b949e; font-weight: bold; }}
      .arcade-zero {{ fill: #f85149; }}
      .sub-text {{ font-family: -apple-system, sans-serif; font-size: 13px; fill: #8b949e; }}
      .sub-title {{ font-family: -apple-system, sans-serif; font-size: 15px; fill: #e6edf3; font-weight: 600; }}
      .banner-text {{ font-family: 'Courier New', monospace; font-size: 18px; fill: #f0f6fc; font-weight: bold; }}
      .coin-text {{ font-family: 'Courier New', monospace; font-size: 13px; fill: #e3b341; font-weight: bold; }}
      @keyframes Blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.15; }} }}
      .blink {{ animation: Blink 1.4s infinite; }}
    </style>
    <g id="space-invader-idle">
      <path d="M8,0 h4 v4 h-4 z M28,0 h4 v4 h-4 z M12,4 h4 v4 h-4 z M24,4 h4 v4 h-4 z M8,8 h24 v4 h-24 z M4,12 h8 v4 h-8 z M16,12 h8 v4 h-8 z M28,12 h8 v4 h-8 z M0,16 h40 v4 h-40 z M0,20 h4 v8 h-4 z M8,20 h24 v4 h-24 z M36,20 h4 v8 h-4 z M8,24 h4 v4 h-4 z M28,24 h4 v4 h-4 z M12,28 h8 v4 h-8 z M24,28 h8 v4 h-8 z" fill="#6e40c9" opacity="0.75" />
    </g>
  </defs>
  <rect width="{width}" height="{height}" rx="12" class="bg" />
  <rect x="0" y="0" width="{width}" height="48" rx="10" class="header-bar" />
  <text x="30" y="30" class="arcade-text">SCORE: <tspan class="arcade-zero">0,000</tspan></text>
  <text x="240" y="30" class="arcade-text">COMMITS: <tspan class="arcade-zero">0</tspan></text>
  <text x="455" y="30" class="arcade-text">LEVEL: <tspan class="arcade-zero">IDLE</tspan></text>
  <use href="#space-invader-idle" transform="translate(650, 13) scale(0.55)" />
  <rect x="690" y="16" width="90" height="14" rx="3" fill="#0d1117" stroke="#f85149" stroke-width="1.5" />
  <rect x="693" y="19" width="8" height="8" rx="1.5" fill="#f85149" class="blink" />
  <text x="45" y="82" class="sub-title">Contribution activity</text>
  <text x="{width - 45}" y="82" text-anchor="end" class="sub-text">0 contributions in the last year</text>
  <rect x="{start_x - 18}" y="{start_y - 16}" width="{grid_w + 36}" height="{grid_h + 32}" class="board-box" />'''

        for c in range(cols):
            for r in range(rows):
                x = start_x + c * (cell_size + cell_gap)
                y = start_y + r * (cell_size + cell_gap)
                svg += f'\n  <rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="4" fill="#161b22" stroke="#21262d" stroke-width="1" />'

        svg += f'''
  <rect x="{width//2 - 210}" y="{start_y + 35}" width="420" height="95" rx="8" fill="#0d1117" fill-opacity="0.88" stroke="#30363d" stroke-width="2" />
  <text x="{width//2}" y="{start_y + 72}" text-anchor="middle" class="banner-text">NO CONTRIBUTIONS YET!</text>
  <text x="{width//2}" y="{start_y + 105}" text-anchor="middle" class="coin-text blink">INSERT 1st COMMIT TO START</text>
  <g transform="translate({width//2 - 20}, 305)">
    <text x="44" y="-5" class="arcade-text">Zzz...
      <animate attributeName="y" values="-4;-28;-42" dur="2.5s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0;1;0" dur="2.5s" repeatCount="indefinite" />
    </text>
    <use href="#space-invader-idle" x="0" y="0" />
  </g>
</svg>'''

    # CASE 2: ACTIVE CONTRIBUTIONS MODE (> 0)
    else:
        score = total_contributions * 2 + 150
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%">
  <defs>
    <style>
      .bg {{ fill: #0d1117; }}
      .header-bar {{ fill: #161b22; stroke: #30363d; stroke-width: 1.5; }}
      .board-box {{ fill: #0d1117; stroke: #21262d; stroke-width: 2; rx: 8px; }}
      .arcade-text {{ font-family: 'Courier New', monospace; font-size: 15px; fill: #8b949e; font-weight: bold; }}
      .arcade-val {{ fill: #f0f6fc; }}
      .sub-text {{ font-family: -apple-system, sans-serif; font-size: 13px; fill: #8b949e; }}
      .sub-title {{ font-family: -apple-system, sans-serif; font-size: 15px; fill: #e6edf3; font-weight: 600; }}
      .float-text {{ font-family: 'Courier New', monospace; font-size: 13px; fill: #56d364; font-weight: bold; }}
      .commit-text {{ font-family: 'Courier New', monospace; font-size: 13px; fill: #7ee787; font-weight: bold; }}
      @keyframes InvaderMove {{
        0%, 100% {{ transform: translate(180px, 305px); }}
        25% {{ transform: translate(310px, 305px); }}
        50% {{ transform: translate(480px, 305px); }}
        75% {{ transform: translate(260px, 305px); }}
      }}
      .invader-group {{ animation: InvaderMove 8s ease-in-out infinite; }}
    </style>
    <g id="space-invader">
      <path d="M8,0 h4 v4 h-4 z M28,0 h4 v4 h-4 z M12,4 h4 v4 h-4 z M24,4 h4 v4 h-4 z M8,8 h24 v4 h-24 z M4,12 h8 v4 h-8 z M16,12 h8 v4 h-8 z M28,12 h8 v4 h-8 z M0,16 h40 v4 h-40 z M0,20 h4 v8 h-4 z M8,20 h24 v4 h-24 z M36,20 h4 v8 h-4 z M8,24 h4 v4 h-4 z M28,24 h4 v4 h-4 z M12,28 h8 v4 h-8 z M24,28 h8 v4 h-8 z" fill="#a371f7" />
    </g>
  </defs>
  <rect width="{width}" height="{height}" rx="12" class="bg" />
  <rect x="0" y="0" width="{width}" height="48" rx="10" class="header-bar" />
  <text x="30" y="30" class="arcade-text">SCORE: <tspan class="arcade-val">{score:,}</tspan></text>
  <text x="240" y="30" class="arcade-text">COMMITS: <tspan class="arcade-val">{total_contributions:,}</tspan></text>
  <text x="470" y="30" class="arcade-text">LEVEL: <tspan class="arcade-val">GITHUB</tspan></text>
  <use href="#space-invader" transform="translate(665, 13) scale(0.55)" />
  <rect x="700" y="16" width="90" height="14" rx="3" fill="#0d1117" stroke="#8b949e" stroke-width="1.5" />
  <rect x="703" y="19" width="65" height="8" rx="1.5" fill="#39d353" />
  <text x="45" y="82" class="sub-title">Contribution activity</text>
  <text x="{width - 45}" y="82" text-anchor="end" class="sub-text">Contributions in the last year</text>
  <rect x="{start_x - 18}" y="{start_y - 16}" width="{grid_w + 36}" height="{grid_h + 32}" class="board-box" />'''

        hit_targets = {(5, 2): "0.6s", (8, 4): "2.4s", (13, 3): "4.2s", (10, 1): "6.0s"}
        idx = 0
        for c in range(cols):
            for r in range(rows):
                x = start_x + c * (cell_size + cell_gap)
                y = start_y + r * (cell_size + cell_gap)
                lvl = cell_levels[idx % len(cell_levels)]
                idx += 1
                if (c, r) in hit_targets:
                    delay = hit_targets[(c, r)]
                    svg += f'''
  <rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="4" fill="#161b22" />
  <rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="4" fill="#39d353">
    <animateTransform attributeName="transform" type="translate" values="0,0; -6,-12; 8,-22; 0,0" begin="{delay}" dur="2s" repeatCount="indefinite" />
  </rect>'''
                else:
                    svg += f'\n  <rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" rx="4" fill="{colors[lvl]}" />'

        svg += f'''
  <text x="{start_x + 5*(cell_size+cell_gap)}" y="{start_y}" class="commit-text">COMMIT!
    <animate attributeName="y" values="{start_y + 40};{start_y - 15}" dur="2s" begin="0.6s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0;1;0" dur="2s" begin="0.6s" repeatCount="indefinite" />
  </text>
  <text x="{start_x + 10*(cell_size+cell_gap)}" y="{start_y}" class="float-text">+1 contribution
    <animate attributeName="y" values="{start_y + 35};{start_y - 15}" dur="2.2s" begin="1.4s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0;1;0" dur="2.2s" begin="1.4s" repeatCount="indefinite" />
  </text>
  <g class="invader-group">
    <rect x="6" y="-20" width="4" height="18" rx="2" fill="#58a6ff">
      <animate attributeName="y" values="-10;-180" dur="0.7s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="1;0" dur="0.7s" repeatCount="indefinite" />
    </rect>
    <rect x="30" y="-20" width="4" height="18" rx="2" fill="#39d353">
      <animate attributeName="y" values="-10;-195" dur="0.7s" begin="0.35s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="1;0" dur="0.7s" begin="0.35s" repeatCount="indefinite" />
    </rect>
    <use href="#space-invader" x="0" y="0" />
  </g>
</svg>'''

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(svg)


if __name__ == "__main__":
    total, levels = fetch_github_contributions(GITHUB_USERNAME, GITHUB_TOKEN)
    build_svg(total, levels, "github-contribution-shooter.svg")
