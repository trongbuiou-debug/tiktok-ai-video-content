# ---------- new props ----------
def cup(d, x, y, t, steam=True, s=1.0):
    d.rounded_rectangle((x - 34 * s, y - 50 * s, x + 34 * s, y + 10 * s), 10, fill=(250, 250, 245), outline=C["ink"], width=4)
    d.ellipse((x - 34 * s, y - 60 * s, x + 34 * s, y - 40 * s), fill=(200, 140, 60), outline=C["ink"], width=3)
    d.rounded_rectangle((x - 50 * s, y + 4 * s, x + 50 * s, y + 18 * s), 6, fill=(240, 240, 235), outline=C["ink"], width=3)
    if steam:
        for k in range(3):
            ph = (t * 0.9 + k / 3) % 1; xx = x - 15 * s + k * 15 * s + math.sin(t * 4 + k) * 6
            yy = y - 70 * s - ph * 60 * s; r = 6 + 6 * ph
            d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 255, 255), width=3)

def rings(d, cx, cy, n=3, alpha=1.0):
    for k in range(n):
        x = cx - 150 + k * 150
        d.ellipse((x - 46, cy - 14, x + 46, cy + 14), outline=(240, 236, 225), width=7)

def table2(im, cx, cy, w, state, t, nrings=0, foggy=False):
    table(im, cx, cy, w, "shiny" if state == "shiny" else "dull", t)
    d = ImageDraw.Draw(im)
    if foggy:
        fog = Image.new("RGBA", im.size, (0, 0, 0, 0)); fd = ImageDraw.Draw(fog)
        fd.rounded_rectangle((cx - w / 2 + 6, cy - 34, cx + w / 2 - 6, cy + 40), 12, fill=(240, 235, 225, 120))
        im.alpha_composite(fog)
    if nrings: rings(d, cx, cy, nrings)

def stage(im, t, finish_dim=0.0, swell=0.0, blobs=0, wax=0.0):
    """cross-section of table top: finish layer + wood"""
    d = ImageDraw.Draw(im)
    top = 640
    # wood
    d.rectangle((0, top + 70, W, H), fill=(165, 105, 60))
    for k in range(7):
        yy = top + 110 + k * 70
        amp = 10 + 14 * swell
        pts = [(x, yy + amp * math.sin(x / 70 + k)) for x in range(0, W + 20, 20)]
        d.line(pts, fill=(125, 75, 40), width=int(6 + 6 * swell))
    # finish layer
    fc = (int(235 - 50 * finish_dim), int(200 - 60 * finish_dim), int(140 - 50 * finish_dim))
    d.rectangle((0, top, W, top + 70), fill=fc); d.line((0, top, W, top), fill=C["ink"], width=5); d.line((0, top + 70, W, top + 70), fill=C["ink"], width=4)
    d.text((20, top + 35), "LỚP PHỦ", font=font(28, FONT2), fill=(120, 70, 30), anchor="lm")
    d.text((20, top + 160), "GỖ", font=font(34, FONT2), fill=(90, 50, 20), anchor="lm")
    rnd = random.Random(7)
    for k in range(blobs):
        x = 260 + rnd.randint(0, 380); y = top + 15 + rnd.randint(0, 40)
        d.ellipse((x - 14, y - 10, x + 14, y + 10), fill=(250, 250, 250), outline=(200, 200, 200))
    if wax > 0:
        d.rectangle((0, top - 22 * wax, W * min(1, wax * 1.2), top), fill=(255, 215, 80)); d.line((0, top - 22 * wax, W * min(1, wax * 1.2), top - 22 * wax), fill=C["ink"], width=3)

def qmarks(d, x, y, t):
    for k, (dx, dy) in enumerate([(-130, -40), (120, -70)]):
        yy = y + dy + math.sin(t * 5 + k) * 8
        d.ellipse((x + dx - 26, yy - 26, x + dx + 26, yy + 26), fill=C["white"], outline=C["ink"], width=4)
        d.text((x + dx, yy), "?", font=font(40), fill=C["blue"], anchor="mm")

def droplet_fall(d, x, t, top, beaded):
    y = min(top - 30, 300 + t * 900)
    if y < top - 30 or not beaded:
        drop_small(d, x, y)
    else:
        d.ellipse((x - 26, top - 58, x + 26, top - 22), fill=(120, 195, 255), outline=C["ink"], width=3)
        d.ellipse((x - 10, top - 50, x - 2, top - 42), fill=C["white"])

