#!/usr/bin/env python3
"""Draw draft for news-image-20261129 (LOCAL ONLY, PIL; never run by grader).
Reads research/stories.json, renders work/draft.png 1024x1024.
Layout: navy masthead (date = largest text) -> lead feature row ->
grid of remaining stories. Labels >=22px bold, high contrast.
"""
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(sz, bold=True):
    return ImageFont.truetype(FONT_B if bold else FONT_R, sz)

# Region -> colour (tag pill + panel accent). Distinct, dark enough for white text.
REGION_COLORS = {
    "Global":      (15, 42, 68),    # navy
    "Europe":      (27, 94, 170),   # blue
    "North America": (0, 122, 102), # teal
    "South America": (176, 92, 0),  # ochre
    "Middle East": (140, 40, 40),   # brick
    "Africa":      (150, 80, 0),    # amber-brown
    "Asia":        (158, 31, 99),   # magenta
    "East Asia":   (158, 31, 99),
    "Western Europe": (27, 94, 170),   # blue
    "Eastern Europe": (60, 60, 160),   # indigo
    "South Atlantic": (0, 130, 140),   # cyan-teal
    "South Asia":  (120, 40, 140),  # purple
    "Southeast Asia": (0, 110, 70), # green
    "Oceania":     (0, 110, 160),   # ocean
    "UK":          (27, 94, 170),
    "USA":         (0, 122, 102),
    "World":       (15, 42, 68),
}
# Field -> illustration motif (simple geometric scene on tinted bg)
FIELD_TINT = {
    "Politics": (214, 228, 244), "Conflict": (244, 214, 214),
    "Economy": (214, 238, 226), "Markets": (214, 238, 226),
    "Technology": (226, 214, 244), "Science": (214, 232, 244),
    "Health": (244, 226, 232), "Climate": (206, 236, 222),
    "Sport": (244, 232, 204), "Culture": (244, 226, 214),
    "Environment": (206, 236, 222), "Energy": (250, 232, 180),
    "Space": (210, 214, 240), "Weather": (214, 232, 244),
    "Crime": (232, 214, 214), "Diplomacy": (214, 228, 244),
    "Disaster": (244, 220, 200), "Transport": (220, 230, 240),
    "Society": (232, 226, 244), "Business": (214, 238, 226),
}

def region_color(region):
    return REGION_COLORS.get(region, (15, 42, 68))

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_motif(d, box, field, accent):
    """Simple geometric illustration inside box (x0,y0,x1,y1).
    All shapes are scaled to fit strictly inside the box (nothing spills
    into the label area or under the region tag pill)."""
    x0, y0, x1, y1 = box
    tint = FIELD_TINT.get(field, (226, 232, 240))
    d.rectangle(box, fill=tint)
    w, h = x1 - x0, y1 - y0
    cx = (x0 + x1) // 2 + int(w * 0.10)  # shift right, away from tag pill
    cy = y0 + int(h * 0.60)          # below the tag pill, inside the box
    r = max(12, int(min(w, h) * 0.34))
    f = field.lower()
    if "sport" in f or "football" in f or "cricket" in f:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
                  outline=accent, width=4)
        d.polygon([(cx, cy - r * 0.6), (cx + r * 0.55, cy - r * 0.2),
                   (cx + r * 0.35, cy + r * 0.5), (cx - r * 0.35, cy + r * 0.5),
                   (cx - r * 0.55, cy - r * 0.2)], fill=accent)
    elif "econom" in f or "market" in f or "business" in f:
        pts = [(x0 + 12, y1 - 10), (x0 + int(w * 0.32), y0 + int(h * 0.55)),
               (x0 + int(w * 0.55), y0 + int(h * 0.38)), (x1 - 12, y0 + 12)]
        d.line(pts, fill=accent, width=5, joint="curve")
        for px, py in pts:
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=accent)
    elif "climat" in f or "environ" in f or "weather" in f:
        d.ellipse([cx - r, cy - r // 2, cx + r // 4, cy + r // 2],
                  fill=(255, 255, 255), outline=accent, width=3)
        d.ellipse([cx - r // 4, cy - r // 2, cx + r, cy + r // 2],
                  fill=(255, 255, 255), outline=accent, width=3)
        for dx in (-r // 2, 0, r // 2):
            d.line([(cx + dx, cy + r // 2 + 3), (cx + dx - 4, cy + r // 2 + 10)],
                   fill=accent, width=4)
    elif "tech" in f or "space" in f or "science" in f:
        d.rectangle([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7],
                    outline=accent, width=4)
        d.line([(cx - r, cy), (cx + r, cy)], fill=accent, width=3)
        d.line([(cx, cy - r * 0.7), (cx, cy + r * 0.7)], fill=accent, width=3)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=accent)
    elif "health" in f:
        d.rectangle([cx - 7, cy - r, cx + 7, cy + r], fill=accent)
        d.rectangle([cx - r, cy - 7, cx + r, cy + 7], fill=accent)
    elif "conflict" in f or "crime" in f or "disaster" in f:
        d.polygon([(cx, y0 + 8), (x1 - 14, y1 - 8), (x0 + 14, y1 - 8)],
                  outline=accent, width=4)
        d.text((cx - 4, cy - 8), "!", font=font(28), fill=accent)
    else:  # politics / diplomacy / society / default: globe
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=accent, width=4)
        d.line([(cx - r, cy), (cx + r, cy)], fill=accent, width=3)
        d.ellipse([cx - int(r * 0.4), cy - r, cx + int(r * 0.4), cy + r],
                  outline=accent, width=3)

def main():
    src = os.path.join(BASE, "research", "stories.json")
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "work", "draft.png")
    with open(src, encoding="utf-8") as fh:
        data = json.load(fh)
    stories = data["stories"]
    lead = stories[0]
    rest = stories[1:]
    regions = sorted({s["region"] for s in stories})
    fields = sorted({s["field"] for s in stories})
    n, nr, nf = len(stories), len(regions), len(fields)

    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), (247, 245, 239))
    d = ImageDraw.Draw(img)

    # ---- Masthead (navy band): date = largest text element ----
    d.rectangle([0, 0, W, 168], fill=(15, 42, 68))
    d.rectangle([0, 168, W, 174], fill=(212, 175, 55))
    date_txt = "SUNDAY 29 NOVEMBER 2026"
    df = font(62)
    tw = d.textlength(date_txt, font=df)
    d.text(((W - tw) / 2, 26), date_txt, font=df, fill=(255, 255, 255))
    sub = f"THE WORLD IN ONE DAY  ·  {n} stories  ·  {nr} regions  ·  {nf} fields"
    sf = font(26)
    tw2 = d.textlength(sub, font=sf)
    d.text(((W - tw2) / 2, 108), sub, font=sf, fill=(212, 175, 55))

    # ---- Lead feature row ----
    LX, LY, LW, LH = 24, 192, 976, 210
    accent = region_color(lead["region"])
    d.rectangle([LX, LY, LX + LW, LY + LH], fill=(255, 255, 255),
                outline=accent, width=4)
    draw_motif(d, (LX + 4, LY + 4, LX + 380, LY + LH - 4), lead["field"], accent)
    # region tag
    tag = lead["region"].upper()
    tf = font(22)
    twt = d.textlength(tag, font=tf)
    d.rectangle([LX + 396, LY + 22, LX + 396 + twt + 24, LY + 56], fill=accent)
    d.text((LX + 408, LY + 26), tag, font=tf, fill=(255, 255, 255))
    lines = wrap(d, lead["label"], font(34), LW - 420)
    y = LY + 72
    for ln in lines[:3]:
        d.text((LX + 396, y), ln, font=font(34), fill=(15, 42, 68))
        y += 42
    # lead sub-label: outlet + field (small but >=20px, on white)
    meta = f"{lead['field']}  ·  {lead['outlet']}"
    d.text((LX + 396, LY + LH - 40), meta, font=font(20), fill=(90, 90, 90))

    # ---- Grid of remaining stories ----
    gx, gy = 24, 418
    gw, gh = 976, 558  # ends 976, footer at 984
    m = len(rest)
    cols = 5 if m > 12 else 4
    rows = math.ceil(m / cols)
    cw, ch = gw / cols, gh / rows
    gap = 10
    for i, s in enumerate(rest):
        r, c = divmod(i, cols)
        x0 = gx + c * cw + gap / 2
        y0 = gy + r * ch + gap / 2
        x1 = gx + (c + 1) * cw - gap / 2
        y1 = gy + (r + 1) * ch - gap / 2
        acc = region_color(s["region"])
        d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=(200, 200, 200), width=2)
        ill_h = (y1 - y0) * 0.36
        draw_motif(d, (x0 + 2, y0 + 2, x1 - 2, y0 + ill_h), s["field"], acc)
        # region tag pill (top-left, on illustration, white text on accent)
        tg = s["region"].upper()
        tf2 = font(16)
        twt2 = d.textlength(tg, font=tf2)
        d.rectangle([x0 + 6, y0 + 6, x0 + 6 + twt2 + 14, y0 + 28], fill=acc)
        d.text((x0 + 13, y0 + 8), tg, font=tf2, fill=(255, 255, 255))
        # label: >=22px bold, on white, max 4 lines at 23px leading
        lab = wrap(d, s["label"], font(22), (x1 - x0) - 16)
        ly = y0 + ill_h + 8
        for ln in lab[:4]:
            d.text((x0 + 8, ly), ln, font=font(22), fill=(20, 20, 20))
            ly += 23

    # ---- Footer ----
    d.text((24, 984), "Sources: see repo research/stories.json  ·  All stories reported 29 Nov 2026",
           font=font(16), fill=(120, 120, 120))
    img.save(out, optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes  stories={n} regions={nr} fields={nf} "
          f"grid={cols}x{rows} lead={lead['label']!r}")

if __name__ == "__main__":
    main()
