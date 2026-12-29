"""GreenPulse's independent color calendar. Each saved day gets one draw."""

import calendar
import csv
import secrets
from datetime import date

PALETTE = ("#083B1D", "#17622E", "#329C46", "#56D364")


def update_calendar(day, folder):
    today = date.fromisoformat(day)
    path = folder / "colors.csv"
    colors = {}
    if path.exists():
        with path.open(newline="") as stream:
            rows = csv.reader(stream)
            if next(rows, None) != ["date", "color"]:
                raise ValueError("Unexpected colors.csv header")
            for stamp, color in rows:
                key = date.fromisoformat(stamp)
                if color not in PALETTE or key in colors:
                    raise ValueError(f"Invalid color record for {stamp}")
                colors[key] = color

    if today not in colors:
        colors[today] = secrets.choice(PALETTE)
        with path.open("a", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            if stream.tell() == 0:
                writer.writerow(["date", "color"])
            writer.writerow([day, colors[today]])
    (folder / "calendar.svg").write_text(render(today, colors), encoding="utf-8")


def render(today, colors):
    shade = colors[today]
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="352" viewBox="0 0 840 352" role="img">
<title>GreenPulse • Random color for {today}: {shade}</title>
<rect width="840" height="352" rx="22" fill="#0D1117"/>
<path d="M382 34V318" stroke="#2A323C"/>
<g font-family="DejaVu Sans, sans-serif" fill="#F0F6FC">
<path d="M36 48H47L53 35L61 60L67 48H81" stroke="#56D364" stroke-width="3.5" stroke-linejoin="round" fill="none"/>
<text x="94" y="55" font-size="23" font-weight="bold">GreenPulse</text>
<text x="36" y="108" font-size="13" fill="#A6B2C0" letter-spacing="2">DAILY COLOR  /  RIYADH</text>
<rect x="36" y="128" width="306" height="88" rx="13" fill="{shade}" stroke="#FFFFFF" stroke-opacity=".17"/>
<text x="36" y="258" font-family="DejaVu Sans Mono, monospace" font-size="25">{shade}</text>
<text x="342" y="257" text-anchor="end" font-size="16" fill="#B7C3CF">{today:%d %b %Y}</text>
<g text-anchor="middle">"""]
    for i, color in enumerate(PALETTE):
        x = 36 + i * 79
        if color == shade:
            parts.append(f'<rect x="{x-4}" y="286" width="77" height="30" rx="9" stroke="#E6EDF3" fill="none"/>')
        parts.append(f'<rect x="{x}" y="290" width="69" height="22" rx="6" fill="{color}"/>')

    parts.append(f'<text x="610" y="55" font-size="21" font-weight="bold">{today:%B %Y}</text>')
    for i, label in enumerate(("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")):
        parts.append(f'<text x="{448+i*54}" y="92" font-size="13" fill="#A6B2C0">{label}</text>')
    weeks = calendar.Calendar(firstweekday=6).monthdatescalendar(today.year, today.month)
    for row, week in enumerate(weeks):
        for col, day in enumerate(week):
            if day.month != today.month:
                continue
            x, y = 448 + col * 54, 124 + row * 36
            fill = colors.get(day, "#171E27")
            ink = "#08110A" if fill in PALETTE[2:] else "#FFFFFF" if day in colors else "#91A0B0"
            border = ' stroke="#FFFFFF" stroke-width="2"' if day == today else ""
            parts.append(f'<rect x="{x-22}" y="{y-15}" width="44" height="30" rx="7" fill="{fill}"{border}/>')
            parts.append(f'<text x="{x}" y="{y+5}" font-size="14" fill="{ink}">{day.day}</text>')
    return "\n".join(parts + ["</g></g></svg>\n"])
