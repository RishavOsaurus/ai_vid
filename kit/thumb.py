"""Thumbnail tools: big close-up characters, blurred backgrounds, glow and chunky lettering.
Art is drawn with cairo on 1920x1080 layers, then joined with Pillow. See thumbnail() in a video's shots.py."""
import cairo, math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H = 1920, 1080
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Anton-Regular.ttf')
INK = (.055, .04, .07)
def rgb(h): return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
def layer(fn):
    """run fn(cairo context) on a clear layer and return it as a Pillow image"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush()
    return Image.frombuffer('RGBa', (W, H), bytes(s.get_data()), 'raw', 'BGRa', 0, 1).convert('RGBA')
def spline(c, pts, closed=True, k=.5):
    """smooth curve through points"""
    k *= .55; n = len(pts); g = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n-1, i))]); c.move_to(*pts[0])
    for i in range(n if closed else n-1):
        a, b, d, e = g(i-1), g(i), g(i+1), g(i+2)
        c.curve_to(b[0]+(d[0]-a[0])*k/3, b[1]+(d[1]-a[1])*k/3, d[0]-(e[0]-b[0])*k/3, d[1]-(e[1]-b[1])*k/3, d[0], d[1])
    if closed: c.close_path()
def fill(c, path, base, lw=13, inside=None):
    """fill a path, draw inside() clipped to it, then ink the outline"""
    c.new_path(); path(); c.set_source_rgb(*base); c.fill()
    if inside: c.save(); c.new_path(); path(); c.clip(); inside(); c.restore()
    if lw: c.new_path(); path(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def patch(c, pts, col, a=1, k=1): c.new_path(); spline(c, pts, True, k); c.set_source_rgba(*col, a); c.fill()
def line(c, pts, w, col=INK, a=1, k=1): c.new_path(); spline(c, pts, False, k); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke()
def radial(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()
def stadium(top='0b1230', bottom='1d3a6b', turf='1f6a3a', blur=9, seed=4):
    def d(c):
        R = random.Random(seed); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb(top)); g.add_color_stop_rgb(1, *rgb(bottom)); c.set_source(g); c.paint()
        for _ in range(2600):
            x, y = R.uniform(0, W), R.uniform(330, 760); v = R.uniform(.15, .55); c.arc(x, y, R.uniform(6, 12), 0, 6.3); c.set_source_rgba(v, v*R.uniform(.7, 1), v*R.uniform(.8, 1.3), .8); c.fill()
        c.rectangle(0, 760, W, 320); c.set_source_rgb(*rgb(turf)); c.fill()
        for bx in (120, 760, 1240, 1780):
            for i in range(10): c.arc(bx-80+(i % 5)*40, 90+(i//5)*44, 17, 0, 6.3); c.set_source_rgb(1, 1, .93); c.fill()
            radial(c, bx, 110, 420, (.8, .9, 1), .5)
    return layer(d).filter(ImageFilter.GaussianBlur(blur))
def under(base, art, outline=0, col=(255, 255, 255), glow=0, gcol=(255, 255, 255), shadow=0):
    """paste art with an optional sticker outline, glow and drop shadow"""
    a = art.getchannel('A')
    if shadow: base.paste((0, 0, 0), (0, 0), a.transform((W, H), Image.AFFINE, (1, 0, -14, 0, 1, -18)).filter(ImageFilter.GaussianBlur(shadow)).point(lambda v: int(v*.7)))
    fat = a
    if outline: fat = a.filter(ImageFilter.GaussianBlur(outline/2)).point(lambda v: min(255, max(0, (v-8)*12)))
    if glow: base.paste(gcol, (0, 0), fat.filter(ImageFilter.GaussianBlur(glow)).point(lambda v: min(255, int(v*1.1))))
    if outline: base.paste(col, (0, 0), fat)
    base.paste(art, (0, 0), art); return base
def words(txt, x, y, size, top, bottom=None, stroke=22, rot=0, skew=.12):
    """chunky slanted lettering centred on x,y with a two-tone fill"""
    f = ImageFont.truetype(FONT, size); m = Image.new('L', (W, H)); o = Image.new('L', (W, H))
    ImageDraw.Draw(m).text((W/2, H/2), txt, 255, f, anchor='mm'); ImageDraw.Draw(o).text((W/2, H/2), txt, 255, f, anchor='mm', stroke_width=stroke)
    b = m.getbbox(); g = Image.new('RGB', (1, H)); t = [int(top[i:i+2], 16) for i in (0, 2, 4)]; e = bottom or top; e = [int(e[i:i+2], 16) for i in (0, 2, 4)]
    for q in range(H): k = max(0, min(1, (q-b[1])/(b[3]-b[1]))); g.putpixel((0, q), tuple(int(t[i]+(e[i]-t[i])*k) for i in range(3)))
    r = Image.new('RGBA', (W, H)); r.paste((14, 10, 18), (0, 0), o); r.paste(g.resize((W, H)), (0, 0), m)
    r = r.transform((W, H), Image.AFFINE, (1, skew, -skew*H/2, 0, 1, 0), Image.BICUBIC).rotate(rot, Image.BICUBIC)
    p = Image.new('RGBA', (W, H)); p.paste(r, (int(x-W/2), int(y-H/2))); return p
def bill(c, x, y, s=1, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    fill(c, lambda: c.rectangle(-150, -68, 300, 136), rgb('7fcf7a'), 9, lambda: (c.rectangle(-150, 30, 300, 60), c.set_source_rgb(*rgb('5fae62')), c.fill()))
    c.rectangle(-130, -50, 260, 100); c.set_source_rgb(*rgb('2f7a45')); c.set_line_width(6); c.stroke(); c.new_path(); c.arc(0, 0, 42, 0, 6.3); c.set_source_rgb(*rgb('dff5cf')); c.fill_preserve(); c.set_source_rgb(*rgb('2f7a45')); c.stroke()
    c.select_font_face('Arial', 0, 1); c.set_font_size(66); e = c.text_extents('$'); c.move_to(-e.width/2-e.x_bearing, 23); c.show_text('$'); c.restore()
def show(c, im):
    """put the finished picture on the kit's thumbnail canvas"""
    b = bytearray(im.convert('RGBA').tobytes('raw', 'BGRA')); c.set_source_surface(cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, W, H, W*4), 0, 0); c.paint()
