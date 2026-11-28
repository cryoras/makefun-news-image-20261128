from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
S = 4
PAPER = "#F4EFE4"
NAVY = "#102235"
MUTED = "#405264"
RED = "#C43D3D"
AMBER = "#D39A2E"
TEAL = "#2B7C78"
SLATE = "#42658A"
ORANGE = "#D66A32"
MAGENTA = "#A94763"
WHITE = "#FFFFFF"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def f(path, size):
    return ImageFont.truetype(path, size * S)

def box(draw, xy, fill, outline=None, width=1):
    draw.rectangle(tuple(int(v * S) for v in xy), fill=fill, outline=outline,
                   width=max(1, int(width * S)))

def line(draw, xy, fill, width=1):
    draw.line(tuple(int(v * S) for v in xy), fill=fill, width=max(1, int(width * S)))

def poly(draw, pts, fill):
    draw.polygon([(int(x * S), int(y * S)) for x, y in pts], fill=fill)

def ellipse(draw, xy, fill, outline=None, width=1):
    draw.ellipse(tuple(int(v * S) for v in xy), fill=fill, outline=outline,
                 width=max(1, int(width * S)))

def text_width(draw, txt, font):
    return draw.textbbox((0, 0), txt, font=font)[2]

def wrap(draw, txt, font, max_width, max_lines=None):
    words = txt.split()
    lines, current = [], ""
    for word in words:
        candidate = word if not current else current + " " + word
        if text_width(draw, candidate, font) <= max_width * S:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if max_lines and len(lines) > max_lines:
        # Keep all supplied words while making the final line fit by using a
        # slightly smaller caption font only when a very long fact requires it.
        return lines
    return lines

def draw_icon(draw, kind, x, y, color, scale=1.0):
    # Small, flat symbols deliberately sit in the reserved right-hand gutter.
    if kind == "clinic":
        box(draw, (x + 13*scale, y + 8*scale, x + 55*scale, y + 49*scale), color)
        box(draw, (x + 28*scale, y + 14*scale, x + 40*scale, y + 43*scale), WHITE)
        box(draw, (x + 20*scale, y + 22*scale, x + 48*scale, y + 34*scale), WHITE)
    elif kind == "school":
        poly(draw, [(x+7*scale,y+30*scale),(x+34*scale,y+7*scale),(x+62*scale,y+30*scale)], color)
        box(draw, (x+15*scale,y+29*scale,x+53*scale,y+51*scale), color)
        box(draw, (x+30*scale,y+37*scale,x+39*scale,y+51*scale), PAPER)
    elif kind == "ballot":
        box(draw, (x+10*scale,y+23*scale,x+56*scale,y+52*scale), color)
        poly(draw, [(x+16*scale,y+23*scale),(x+24*scale,y+9*scale),(x+49*scale,y+9*scale),(x+56*scale,y+23*scale)], color)
        box(draw, (x+25*scale,y+20*scale,x+43*scale,y+24*scale), PAPER)
        line(draw, (x+34*scale,y+3*scale,x+34*scale,y+20*scale), color, 3)
    elif kind == "rig":
        line(draw, (x+12*scale,y+51*scale,x+56*scale,y+51*scale), color, 4)
        line(draw, (x+22*scale,y+50*scale,x+32*scale,y+12*scale), color, 3)
        line(draw, (x+46*scale,y+50*scale,x+36*scale,y+12*scale), color, 3)
        line(draw, (x+27*scale,y+31*scale,x+41*scale,y+31*scale), color, 3)
        line(draw, (x+30*scale,y+12*scale,x+38*scale,y+12*scale), color, 3)
        line(draw, (x+37*scale,y+12*scale,x+54*scale,y+4*scale), color, 3)
    elif kind == "quake":
        line(draw, (x+5*scale,y+39*scale,x+17*scale,y+39*scale,x+24*scale,y+17*scale,x+34*scale,y+51*scale,x+44*scale,y+27*scale,x+55*scale,y+39*scale,x+65*scale,y+39*scale), color, 4)
    elif kind == "skate":
        line(draw, (x+8*scale,y+45*scale,x+54*scale,y+45*scale), color, 4)
        line(draw, (x+20*scale,y+39*scale,x+30*scale,y+12*scale,x+43*scale,y+31*scale), color, 5)
        ellipse(draw, (x+48*scale,y+6*scale,x+58*scale,y+16*scale), color)
        poly(draw, [(x+53*scale,y+0*scale),(x+56*scale,y+7*scale),(x+64*scale,y+8*scale),(x+57*scale,y+12*scale),(x+58*scale,y+20*scale),(x+52*scale,y+14*scale),(x+45*scale,y+17*scale),(x+49*scale,y+10*scale)], color)

def draw_lead_icon(draw):
    x, y = 900, 320
    # Drone silhouette and energy lines in the navy panel.
    line(draw, (x-75, y+30, x-12, y+30, x+4, y+13, x+28, y+13), RED, 3)
    line(draw, (x-50, y+52, x-12, y+52, x+7, y+35, x+50, y+35), RED, 3)
    box(draw, (x, y+18, x+62, y+39), WHITE)
    poly(draw, [(x+12,y+18),(x+25,y+2),(x+42,y+18)], WHITE)
    line(draw, (x+3, y+39, x-10, y+53), WHITE, 4)
    line(draw, (x+54, y+39, x+67, y+53), WHITE, 4)
    ellipse(draw, (x-15, y+48, x-7, y+56), RED)
    ellipse(draw, (x+64, y+48, x+72, y+56), RED)

def main():
    im = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(im)

    # Masthead band.
    box(d, (0, 0, 1024, 112), PAPER)
    d.text((30*S, 18*S), "SATURDAY, 28 NOVEMBER 2026", font=f(BOLD, 34), fill=NAVY)
    d.text((30*S, 65*S), "WORLD NEWS • 07 VERIFIED STORIES", font=f(BOLD, 24), fill=MUTED)
    line(d, (20, 112, 1004, 112), NAVY, 2)

    # Lead panel.
    box(d, (20, 132, 1004, 392), NAVY)
    box(d, (20, 132, 29, 392), RED)
    d.text((50*S, 151*S), "EUROPE", font=f(BOLD, 16), fill=RED)
    lead_font = f(BOLD, 52)
    lead_lines = wrap(d, "RUSSIA–UKRAINE DRONE WAR", lead_font, 930)
    d.multiline_text((50*S, 178*S), "\n".join(lead_lines), font=lead_font, fill=WHITE, spacing=2*S)
    lead_caption = "At least 10 civilians died as Russia and Ukraine traded major drone attacks."
    lead_caption_lines = wrap(d, lead_caption, f(FONT, 26), 790)
    d.multiline_text((50*S, 257*S), "\n".join(lead_caption_lines),
                     font=f(FONT, 26), fill=WHITE, spacing=5*S)
    draw_lead_icon(d)

    cards = [
        ("GAZA CLINIC STRIKE KILLS TWO", "MSF said an Israeli strike killed two watchmen at its Gaza City clinic.", RED, "clinic"),
        ("KUNAR SCHOOL BLAST", "Explosion near an Asadabad school killed at least 7 students and injured up to 110.", AMBER, "school"),
        ("TAIWAN VOTES, KMT HOLDS TAIPEI", "KMT’s Chiang Wan-an won Taipei; the DPP doubled its local wins to 10.", TEAL, "ballot"),
        ("FALKLANDS OIL BID REJECTED", "Maritime tribunal voted 18–3 against Argentina’s bid to halt UK-authorised Sea Lion drilling.", SLATE, "rig"),
        ("LOS ANGELES QUAKE", "Magnitude 5.0 quake rattled Southern California; no major damage was reported.", ORANGE, "quake"),
        ("MALININ WINS NHK TROPHY", "American Ilia Malinin won in Tokyo with 305.31 points and reached the Grand Prix Final.", MAGENTA, "skate"),
    ]
    # Three rows, two columns, 20px gutters; footer occupies the final strip.
    positions = [(20,414),(522,414),(20,598),(522,598),(20,782),(522,782)]
    card_w, card_h = 482, 164
    for (headline, caption, color, icon), (x, y) in zip(cards, positions):
        box(d, (x, y, x+card_w, y+card_h), PAPER, outline="#D8D0C3", width=1)
        box(d, (x, y, x+card_w, y+8), color)
        # Reserve the upper-right corner for the symbol; captions use the full width below it.
        text_x, text_w = x + 18, 365
        hfont = f(BOLD, 30)
        hlines = wrap(d, headline, hfont, text_w)
        # Slightly reduce only if a headline would exceed its two-line panel budget.
        if len(hlines) > 2:
            hfont = f(BOLD, 27)
            hlines = wrap(d, headline, hfont, text_w)
        d.multiline_text((text_x*S, (y+24)*S), "\n".join(hlines), font=hfont, fill=NAVY, spacing=2*S)
        hbox = d.multiline_textbbox((0,0), "\n".join(hlines), font=hfont, spacing=2*S)
        cap_y = max(y + 80, y + 30 + (hbox[3]-hbox[1])/S)
        cfont = f(FONT, 18)
        caption_width = card_w - 36
        clines = wrap(d, caption, cfont, caption_width)
        if len(clines) > 2:
            cfont = f(FONT, 17)
            clines = wrap(d, caption, cfont, caption_width)
        d.multiline_text((text_x*S, int(cap_y*S)), "\n".join(clines), font=cfont, fill=MUTED, spacing=3*S)
        draw_icon(d, icon, x+397, y+16, color, 0.8)

    line(d, (20, 958, 1004, 958), NAVY, 2)
    d.text((20*S, 965*S), "FACT-CHECKED • REPORTS PUBLISHED 28 NOV 2026", font=f(FONT, 16), fill=NAVY)

    im = im.resize((W, H), Image.Resampling.LANCZOS)
    im.save("entry.png", format="PNG", optimize=True, compress_level=9)

if __name__ == "__main__":
    main()
