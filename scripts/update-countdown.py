from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
from html import escape

TIMEZONE = ZoneInfo("Europe/Istanbul")

now = datetime.now(TIMEZONE)

new_year = datetime(
    now.year + 1,
    1,
    1,
    0,
    0,
    0,
    tzinfo=TIMEZONE
)

remaining = new_year - now

total_seconds = max(0, int(remaining.total_seconds()))

days, remainder = divmod(total_seconds, 86400)
hours, remainder = divmod(remainder, 3600)
minutes, seconds = divmod(remainder, 60)

countdown = (
    f"{days} DAYS  "
    f"{hours:02d} HOURS  "
    f"{minutes:02d} MIN"
)

svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="800" height="170"
     viewBox="0 0 800 170">

  <defs>
    <linearGradient id="metal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="20%" stop-color="#bfc5ce"/>
      <stop offset="50%" stop-color="#565d69"/>
      <stop offset="75%" stop-color="#c4cbd4"/>
      <stop offset="100%" stop-color="#444b55"/>
    </linearGradient>

    <linearGradient id="screen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#262b33"/>
      <stop offset="100%" stop-color="#080b10"/>
    </linearGradient>

    <filter id="glow">
      <feGaussianBlur stdDeviation="2"/>
    </filter>
  </defs>

  <rect x="5" y="5"
        width="790" height="160"
        rx="25"
        fill="url(#metal)"
        stroke="#e6e8eb"
        stroke-width="3"/>

  <rect x="20" y="20"
        width="760" height="130"
        rx="17"
        fill="url(#screen)"/>

  <text x="400" y="60"
        text-anchor="middle"
        fill="#d6dce5"
        font-family="monospace"
        font-size="23"
        font-weight="bold">
    NEW YEAR {new_year.year}
  </text>

  <text x="400" y="112"
        text-anchor="middle"
        fill="#70f5dc"
        font-family="monospace"
        font-size="33"
        font-weight="bold">
    {escape(countdown)}
  </text>

  <circle cx="42" cy="43" r="5" fill="#aab2bd"/>
  <circle cx="758" cy="43" r="5" fill="#aab2bd"/>

  <circle cx="42" cy="128" r="5" fill="#aab2bd"/>
  <circle cx="758" cy="128" r="5" fill="#aab2bd"/>

</svg>
"""

output = Path("assets/countdown.svg")

output.parent.mkdir(
    parents=True,
    exist_ok=True
)

output.write_text(
    svg.strip(),
    encoding="utf-8"
)

print("Countdown updated!")
print(countdown)