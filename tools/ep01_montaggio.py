import cairocffi as cairo, math, subprocess, os
W, H = 1080, 1920
YEL = (1, 0.82, 0.15)

def ctx():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return s, cairo.Context(s)

def text(cr, s, y, size, color=(1, 1, 1), font="Anton", box=None, x=W / 2):
    cr.select_font_face(font, 0, 1); cr.set_font_size(size)
    xb, yb, w, h, _, _ = cr.text_extents(s)
    if box:
        pad = 28
        cr.set_source_rgba(*box)
        cr.rectangle(x - w / 2 - pad, y - h / 2 - pad * 0.8, w + 2 * pad, h + pad * 1.6); cr.fill()
    cr.set_source_rgba(0, 0, 0, 0.55); cr.move_to(x - w / 2 - xb + 4, y - h / 2 - yb + 6); cr.show_text(s)
    cr.set_source_rgb(*color); cr.move_to(x - w / 2 - xb, y - h / 2 - yb); cr.show_text(s)

def counter(cr, n):
    cr.set_source_rgba(0, 0, 0, 0.55); cr.rectangle(W - 330, 90, 270, 90); cr.fill()
    text(cr, f"CAMPI {n}/7", 135, 52, YEL, x=W - 195)

def tag(cr):
    cr.set_source_rgba(*YEL, 1); cr.rectangle(60, 90, 300, 90); cr.fill()
    text(cr, "EPISODIO 1", 135, 52, (0.1, 0.1, 0.1), x=210)

def save(name, *fns):
    s, cr = ctx()
    for f in fns: f(cr)
    s.write_to_png(name)

save("o1.png", tag, lambda c: text(c, "HO EREDITATO", 1380, 120, box=(0, 0, 0, 0.6)),
     lambda c: text(c, "UN CIRCOLO DI PADEL...", 1530, 100, YEL, box=(0, 0, 0, 0.6)))
save("o2.png", tag, lambda c: counter(c, 0), lambda c: text(c, "...MA E' TUTTO DA RIFARE", 1450, 92, box=(0.75, 0.1, 0.1, 0.85)))
save("o3.png", lambda c: counter(c, 0), lambda c: text(c, "IL MIO OBIETTIVO:", 1330, 90, box=(0, 0, 0, 0.6)),
     lambda c: text(c, "7 CAMPI", 1480, 150, YEL, box=(0, 0, 0, 0.6)))
save("o4.png", lambda c: counter(c, 0), lambda c: text(c, "IL MIGLIOR CLUB", 1380, 100, box=(0, 0, 0, 0.6)),
     lambda c: text(c, "DELLA ZONA", 1520, 100, YEL, box=(0, 0, 0, 0.6)))

def end(cr):
    cr.set_source_rgba(0.03, 0.05, 0.12, 0.78); cr.paint()
    text(cr, "DECIDETE VOI", 330, 130, YEL)
    text(cr, "Cosa faccio adesso?", 460, 60, font="Fira Sans")
    for i, (l, a, b) in enumerate([("A", "LO RIMETTO A NUOVO", "DA SOLO"), ("B", "CHIAMO IL VECCHIO", "MAESTRO DEL CIRCOLO")]):
        y = 640 + i * 360
        cr.set_source_rgba(1, 1, 1, 0.14); cr.rectangle(90, y, W - 180, 300); cr.fill()
        cr.arc(210, y + 150, 80, 0, 2 * math.pi); cr.set_source_rgb(*YEL); cr.fill()
        text(cr, l, y + 150, 110, (0.05, 0.05, 0.15), x=210)
        text(cr, a, y + 105, 66, x=W / 2 + 90)
        text(cr, b, y + 195, 66, x=W / 2 + 90)
    text(cr, "COMMENTA A O B", 1440, 100, YEL)
    text(cr, "Il prossimo episodio segue la scelta piu' votata", 1550, 42, font="Fira Sans")
    cr.set_source_rgba(0.75, 0.1, 0.1, 0.9); cr.rectangle(60, 1660, W - 120, 120); cr.fill()
    text(cr, "...ma qualcuno vuole gia' comprare il club", 1720, 46, font="Fira Sans")
save("o5.png", end)

V = "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p"
def run(args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y"] + args, check=True)
# seg A: gate clip
run(["-i", "c1.mp4", "-i", "o1.png", "-i", "o2.png", "-filter_complex",
     f"[0:v]{V}[b];[b][1:v]overlay=enable='lt(t,3.8)'[x];[x][2:v]overlay=enable='gte(t,3.8)',format=yuv420p,fade=in:st=0:d=0.3[v]",
     "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-c:a", "aac", "-ar", "48000", "-ac", "2", "segA.tmp.mp4"])
run(["-i", "c2.mp4", "-i", "o3.png", "-i", "o4.png", "-filter_complex",
     f"[0:v]{V}[b];[b][1:v]overlay=enable='lt(t,4)'[x];[x][2:v]overlay=enable='gte(t,4)',format=yuv420p[v]",
     "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-c:a", "aac", "-ar", "48000", "-ac", "2", "segB.tmp.mp4"])
# end card over last frame blurred, 5s, with silence
run(["-sseof", "-0.1", "-i", "c2.mp4", "-frames:v", "1", "-vf", "scale=1080:1920,gblur=sigma=18", "last.png"])
run(["-framerate", "30", "-i", "last.png", "-i", "o5.png", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex",
     "[0:v]format=yuv420p,loop=-1:1,trim=duration=5,setpts=N/30/TB[b];[b][1:v]overlay,format=yuv420p,fade=out:st=4.6:d=0.4[v]",
     "-map", "[v]", "-map", "2:a", "-t", "5", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-r", "30", "-c:a", "aac", "segC.tmp.mp4"])
for s in "ABC": os.rename(f"seg{s}.tmp.mp4", f"seg{s}.mp4")
open("list.txt", "w").write("file segA.mp4\nfile segB.mp4\nfile segC.mp4\n")
run(["-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "-movflags", "+faststart", "ep1.mp4"])
print("ok")
