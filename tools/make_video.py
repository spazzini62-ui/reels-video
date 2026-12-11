import cairocffi as cairo, subprocess, math, sys

W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1] if len(sys.argv) > 1 else "video.mp4"
FONT = "Anton"
BODY = "Fira Sans"

def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3

def pop(t):
    t = max(0.0, min(1.0, t))
    s = 1.70158 * 1.5
    t -= 1
    return t * t * ((s + 1) * t + s) + 1

def text(cr, s, x, y, size, font=FONT, color=(1, 1, 1), alpha=1.0, scale=1.0, weight=cairo.FONT_WEIGHT_BOLD, shadow=True):
    if scale <= 0.01 or alpha <= 0.001: return
    cr.save()
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight)
    cr.set_font_size(size)
    xb, yb, ew, eh, _, _ = cr.text_extents(s)
    cr.translate(x, y)
    cr.scale(scale, scale)
    tx = -ew / 2 - xb
    ty = -eh / 2 - yb
    if shadow:
        cr.set_source_rgba(0, 0, 0, 0.35 * alpha)
        cr.move_to(tx + 6, ty + 8)
        cr.show_text(s)
    cr.set_source_rgba(*color, alpha)
    cr.move_to(tx, ty)
    cr.show_text(s)
    cr.restore()

def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()

def bg(cr, t, c1, c2):
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, *c1)
    g.add_color_stop_rgb(1, *c2)
    cr.set_source(g)
    cr.paint()
    # floating bubbles
    for i in range(14):
        px = (i * 211 + 90) % W
        py = (H - ((t * (40 + i * 7) + i * 300) % (H + 200))) + 100
        r = 20 + (i * 13) % 60
        cr.arc(px, py, r, 0, 2 * math.pi)
        cr.set_source_rgba(1, 1, 1, 0.07)
        cr.fill()

YELLOW = (1, 0.85, 0.2)

def card(cr, y, h, alpha, label, body, color):
    cr.save()
    rrect(cr, 90, y, W - 180, h, 40)
    cr.set_source_rgba(1, 1, 1, 0.16 * alpha)
    cr.fill()
    text(cr, label, W / 2, y + h * 0.36, 96, color=color, alpha=alpha)
    text(cr, body, W / 2, y + h * 0.72, 50, font=BODY, alpha=alpha, weight=cairo.FONT_WEIGHT_NORMAL, shadow=False)
    cr.restore()

def handle(cr, alpha=1):
    text(cr, "Francesco Aura  ·  Lo sapevi?", W / 2, H - 150, 40, font=BODY, alpha=0.75 * alpha, shadow=False)

# Scenes: (duration, draw(cr, t))
def s1(cr, t):
    bg(cr, t, (0.05, 0.2, 0.45), (0.0, 0.55, 0.75))
    text(cr, "SOLUZIONE", W / 2, 360, 150, color=YELLOW, scale=pop(t / 0.5))
    text(cr, "del quiz di ieri", W / 2, 500, 60, font=BODY, alpha=ease((t - 0.3) / 0.4), shadow=False)
    # big C badge
    sc = pop((t - 0.9) / 0.6)
    if sc > 0:
        cr.save(); cr.translate(W / 2, 900); cr.scale(sc, sc)
        cr.arc(0, 0, 230, 0, 2 * math.pi); cr.set_source_rgb(*YELLOW); cr.fill()
        cr.restore()
        text(cr, "C", W / 2, 900, 300, color=(0.05, 0.2, 0.45), scale=sc, shadow=False)
    a = ease((t - 1.6) / 0.5)
    text(cr, "BALENOTTERA", W / 2, 1290, 130, alpha=a)
    text(cr, "AZZURRA", W / 2, 1430, 130, alpha=a)
    text(cr, "Hai indovinato? Dimmelo nei commenti", W / 2, 1640, 46, font=BODY, alpha=ease((t - 2.6) / 0.5), shadow=False)
    handle(cr)

def s2(cr, t):
    bg(cr, t + 5, (0.0, 0.3, 0.55), (0.1, 0.1, 0.35))
    text(cr, "IL SUO CUORE...", W / 2, 300, 110, color=YELLOW, alpha=ease(t / 0.4))
    card(cr, 470, 320, ease((t - 0.4) / 0.5), "~180 KG", "quanto un pianoforte", (1, 1, 1))
    card(cr, 850, 320, ease((t - 1.5) / 0.5), "2 BATTITI", "al minuto in immersione", (1, 1, 1))
    card(cr, 1230, 320, ease((t - 2.6) / 0.5), "11 KG vs 20 KG", "giraffa  vs  elefante", (1, 1, 1))
    handle(cr)

def s3(cr, t):
    bg(cr, t + 9, (0.45, 0.05, 0.35), (0.95, 0.35, 0.2))
    text(cr, "NUOVO QUIZ", W / 2, 300, 150, color=YELLOW, scale=pop(t / 0.5))
    a = ease((t - 0.5) / 0.4)
    text(cr, "Quanti cuori", W / 2, 520, 110, alpha=a)
    text(cr, "ha un polpo?", W / 2, 650, 110, alpha=a)
    opts = [("A", "1 cuore"), ("B", "2 cuori"), ("C", "3 cuori")]
    for i, (l, o) in enumerate(opts):
        aa = ease((t - 1.2 - i * 0.4) / 0.4)
        y = 850 + i * 230
        cr.save(); rrect(cr, 140, y, W - 280, 180, 90)
        cr.set_source_rgba(1, 1, 1, 0.2 * aa); cr.fill(); cr.restore()
        cr.arc(250, y + 90, 65, 0, 2 * math.pi); cr.set_source_rgba(*YELLOW, aa); cr.fill()
        text(cr, l, 250, y + 90, 90, color=(0.45, 0.05, 0.35), alpha=aa, shadow=False)
        text(cr, o, W / 2 + 70, y + 90, 80, alpha=aa)
    pulse = 1 + 0.06 * math.sin(t * 6)
    text(cr, "SCRIVI A, B O C NEI COMMENTI", W / 2, 1600, 62, color=YELLOW, alpha=ease((t - 2.6) / 0.4), scale=pulse)
    text(cr, "domani la soluzione", W / 2, 1700, 46, font=BODY, alpha=ease((t - 3) / 0.4), shadow=False)
    handle(cr)

scenes = [(4.5, s1), (4.5, s2), (7.0, s3)]

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "stills":
        for i, (d, f) in enumerate(scenes):
            surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
            f(cairo.Context(surf), d - 0.5)
            surf.write_to_png(f"still{i+1}.png")
        sys.exit()
    total = sum(d for d, _ in scenes)
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i",
                           f"aevalsrc='0.12*sin(2*PI*220*t)*exp(-6*mod(t,0.5))+0.08*sin(2*PI*330*t)*exp(-8*mod(t+0.25,0.5))+0.05*sin(2*PI*110*t)':s=44100:d={total}",
                           "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", OUT + ".tmp.mp4"],
                          stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for d, f in scenes:
        for k in range(int(d * FPS)):
            cr = cairo.Context(surf)
            f(cr, k / FPS)
            # fade in/out per scene
            tt = k / FPS
            fa = max(0, 1 - tt / 0.25, 1 - (d - tt) / 0.25) if (tt < 0.25 or d - tt < 0.25) else 0
            if fa > 0:
                cr.set_source_rgba(0, 0, 0, min(1, fa)); cr.paint()
            surf.flush()
            ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    rc = ff.wait()
    if rc == 0:
        import os; os.rename(OUT + ".tmp.mp4", OUT)
    print("rc", rc)
