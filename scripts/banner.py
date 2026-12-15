#!/usr/bin/env python3
"""Draw the README banners and social preview from the official badge images.   pip install cairocffi pillow"""
import io, math, pathlib, tempfile
import cairocffi as cairo
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "assets/img"
BIG = ["image1.png", "image2.png", "image4.png", "image3.png", "image5.png"]      # Associate, Dev F, Architect F (centre), Dev Pro, Architect Pro
SMALL = ["image6.png", "image7.png", "image8.png", "image9.png", "image10.png"]
ORANGE = (0.851, 0.467, 0.341)
STATS = [("5", "proctored exams"), ("10", "official badges"), ("30", "free courses"), ("150+", "practice questions")]
T = {
    "dark": dict(bg0=(0.055, 0.047, 0.043), bg1=(0.13, 0.085, 0.065), ink=(0.98, 0.96, 0.94), sub=(0.74, 0.70, 0.66), glow=0.55, line=(1, 1, 1, 0.07), pill=(1, 1, 1, 0.08), shadow=0.55),
    "light": dict(bg0=(0.985, 0.965, 0.94), bg1=(1.0, 0.90, 0.83), ink=(0.12, 0.10, 0.09), sub=(0.40, 0.36, 0.33), glow=0.38, line=(0.85, 0.47, 0.34, 0.13), pill=(0.85, 0.47, 0.34, 0.13), shadow=0.22),
}

def surf(name, size):
    """Badge trimmed to its visible area and centred in a size x size box, so every badge sits on the same centre line."""
    im = Image.open(IMG / name).convert("RGBA")
    if im.getchannel("A").getextrema()[0] == 255:                       # square badge with no transparency: round the corners
        from PIL import ImageDraw
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=int(im.width * 0.2), fill=255); im.putalpha(m)
    im = im.crop(im.getchannel("A").getbbox())
    k = size / max(im.size); im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    box = Image.new("RGBA", (size, size), (0, 0, 0, 0)); box.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
    b = io.BytesIO(); box.save(b, "PNG"); b.seek(0)
    return cairo.ImageSurface.create_from_png(b)

def text(c, s, x, y, size, col, bold=False, family="Inter", center=False, spacing=0):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    w = sum(c.text_extents(ch)[4] + spacing for ch in s) - spacing if spacing else c.text_extents(s)[4]
    if center: x -= w / 2
    c.set_source_rgba(*col) if len(col) == 4 else c.set_source_rgb(*col)
    if spacing:
        for ch in s:
            c.move_to(x, y); c.show_text(ch); x += c.text_extents(ch)[4] + spacing
    else:
        c.move_to(x, y); c.show_text(s)
    return w

def badge(c, name, cx, cy, size, th):
    s = surf(name, int(size * 2))
    for i in range(14, 0, -1):                                           # soft shadow
        c.set_source_rgba(0, 0, 0, th["shadow"] * 0.035)
        c.arc(cx, cy + size * 0.07, size * 0.44 + i * 2.2, 0, 2 * math.pi); c.fill()
    c.save(); c.translate(cx, cy); c.scale(0.5, 0.5)
    c.set_source_surface(s, -size, -size); c.paint(); c.restore()

def draw(path, t, W=1600, H=720):
    th = T[t]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *th["bg1"]); g.add_color_stop_rgb(0.62, *th["bg0"]); c.set_source(g); c.paint()
    # glow behind the badges
    for (gx, gy, r, a) in [(W / 2, 250, 620, th["glow"]), (W / 2 - 430, 300, 330, th["glow"] * 0.45), (W / 2 + 430, 300, 330, th["glow"] * 0.45)]:
        rg = cairo.RadialGradient(gx, gy, 0, gx, gy, r); rg.add_color_stop_rgba(0, 1.0, 0.50, 0.25, a); rg.add_color_stop_rgba(1, 1.0, 0.50, 0.25, 0)
        c.set_source(rg); c.paint()
    # orbit rings
    c.set_line_width(1.5)
    for r in (300, 430, 570, 720):
        c.set_source_rgba(*th["line"]); c.arc(W / 2, 760, r + 250, math.pi, 2 * math.pi); c.stroke()
    # tiny sparks
    import random
    rnd = random.Random(5)
    for _ in range(70):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, 430), rnd.uniform(0.8, 2.4)
        c.set_source_rgba(1.0, 0.62, 0.38, rnd.uniform(0.15, 0.6)); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    # straight grid: five exam badges on one line, the five other badges centred under them
    STEP = 268
    for i, (big, small) in enumerate(zip(BIG, SMALL)):
        cx = W / 2 + (i - 2) * STEP
        badge(c, big, cx, 168, 228, th)
        badge(c, small, cx, 384, 124, th)
    # title
    y = 548
    c.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(74)
    a, b = "awesome-claude-", "certifications"
    wa, wb = c.text_extents(a)[4], c.text_extents(b)[4]
    x = (W - wa - wb) / 2
    text(c, a, x, y, 74, th["ink"], True, "Inter Display"); text(c, b, x + wa, y, 74, ORANGE, True, "Inter Display")
    text(c, "Every Claude certification and badge, from zero to exam day.", W / 2, y + 52, 30, th["sub"], center=True)
    # stats line
    parts = [f"{n} {l}" for n, l in STATS]
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(23)
    widths = [c.text_extents(p)[4] + 52 for p in parts]; total = sum(widths) + 16 * (len(parts) - 1)
    x = (W - total) / 2; yy = y + 82
    def pill(x, w, fill):
        r = 23; c.new_sub_path(); c.arc(x + w - r, yy + r, r, -math.pi / 2, math.pi / 2); c.arc(x + r, yy + r, r, math.pi / 2, 3 * math.pi / 2); c.close_path()
        c.set_source_rgba(*fill); c.fill()
    for (n, l), w in zip(STATS, widths):
        pill(x, w, th["pill"])
        nw = text(c, n, x + 26, yy + 31, 23, ORANGE, True); text(c, " " + l, x + 26 + nw, yy + 31, 23, th["sub"])
        x += w + 16
    s.write_to_png(str(path))

def social(path):
    tmp = pathlib.Path(tempfile.mkdtemp()) / "b.png"; draw(tmp, "dark", 1600, 800)
    Image.open(tmp).resize((1280, 640), Image.LANCZOS).save(path)

if __name__ == "__main__":
    out = ROOT / "assets"
    draw(out / "claude-certifications-banner-dark.png", "dark"); draw(out / "claude-certifications-banner-light.png", "light"); social(out / "social-preview.png")
    print("wrote banners and social preview")
