"""Thinklytics AI deck theme — palette, type scale and every drawing primitive.

Single source of truth. Change a colour or a size here and re-run build_deck.py;
nothing in the slide builders hard-codes a hex value or a font name.
"""

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

# ---------------------------------------------------------------- palette

BG        = RGBColor(0x0F, 0x12, 0x26)   # deep indigo canvas
BG_DEEP   = RGBColor(0x08, 0x0A, 0x1A)   # divider slides, one step darker
PANEL     = RGBColor(0x1A, 0x1E, 0x3C)   # raised card
PANEL_HI  = RGBColor(0x22, 0x27, 0x4A)   # emphasised card
STROKE    = RGBColor(0x2A, 0x30, 0x60)   # card border / hairline
STROKE_HI = RGBColor(0x3A, 0x44, 0x82)

TEXT      = RGBColor(0xF2, 0xF4, 0xFF)   # primary
TEXT_DIM  = RGBColor(0x9A, 0xA3, 0xC4)   # secondary / captions
TEXT_MUTE = RGBColor(0x66, 0x6E, 0x94)   # footer, tertiary

CYAN      = RGBColor(0x22, 0xD3, 0xEE)   # primary accent
CYAN_DEEP = RGBColor(0x0E, 0x74, 0x90)
VIOLET    = RGBColor(0xA7, 0x8B, 0xFA)   # secondary accent
MINT      = RGBColor(0x34, 0xD3, 0x99)   # positive / "yes"
CORAL     = RGBColor(0xFB, 0x71, 0x85)   # negative / "no"
AMBER     = RGBColor(0xF5, 0x9E, 0x0B)   # caution

# ---------------------------------------------------------------- type

FONT      = "Aptos"      # ships with Office on macOS and Windows
FONT_MONO = "Consolas"

SZ_HERO      = Pt(46)
SZ_TITLE     = Pt(30)
SZ_SUB       = Pt(17)
SZ_BODY      = Pt(15)
SZ_BODY_SM   = Pt(13)
SZ_LABEL     = Pt(12)
SZ_EYEBROW   = Pt(11)
SZ_FOOTER    = Pt(9)
SZ_DIVIDER   = Pt(40)
SZ_BIGNUM    = Pt(26)

# ---------------------------------------------------------------- canvas

W = Inches(13.333)
H = Inches(7.5)

M_L = Inches(0.72)                  # left margin
M_R = Inches(0.72)
CONTENT_W = W - M_L - M_R
TITLE_Y = Inches(0.62)
BODY_Y = Inches(1.72)               # first content baseline on a titled slide
BODY_H = Inches(4.85)               # usable height below the title
FOOTER_Y = Inches(6.92)

FOOTER_TEXT = "Thinklytics AI"


# ---------------------------------------------------------------- helpers

def _fill(shape, color):
    if color is None:
        shape.fill.background()
    else:
        shape.fill.solid()
        shape.fill.fore_color.rgb = color


def _line(shape, color, pt=1):
    if color is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = color
        shape.line.width = Pt(pt)


def textbox(slide, x, y, w, h, *, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    return tb, tf


def write(tf, lines, *, size=SZ_BODY, color=TEXT, bold=False, align=PP_ALIGN.LEFT,
          space_after=Pt(8), line_spacing=1.18, font=FONT, italic=False):
    """Fill a text frame. `lines` is a str or a list of str / (text, overrides) pairs."""
    if isinstance(lines, str):
        lines = [lines]
    tf.clear()
    for i, item in enumerate(lines):
        over = {}
        if isinstance(item, tuple):
            item, over = item
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = over.get("align", align)
        p.space_after = over.get("space_after", space_after)
        p.line_spacing = over.get("line_spacing", line_spacing)
        r = p.add_run()
        r.text = item
        f = r.font
        f.name = over.get("font", font)
        f.size = over.get("size", size)
        f.bold = over.get("bold", bold)
        f.italic = over.get("italic", italic)
        f.color.rgb = over.get("color", color)
    return tf


def rect(slide, x, y, w, h, *, fill=PANEL, line=STROKE, line_pt=1, radius=0.08,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    sh = slide.shapes.add_shape(shape, x, y, w, h)
    _fill(sh, fill)
    _line(sh, line, line_pt)
    sh.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            sh.adjustments[0] = radius
        except (IndexError, ValueError):
            pass
    sh.text_frame.word_wrap = True
    return sh


def card(slide, x, y, w, h, label=None, body=None, *, accent=CYAN, fill=PANEL,
         label_size=SZ_LABEL, body_size=SZ_BODY_SM, pad=Inches(0.24), bar=True):
    """The workhorse: a bordered panel with an optional accent bar, label and body."""
    sh = rect(slide, x, y, w, h, fill=fill)
    if bar:
        b = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + pad, y + pad, Pt(3), Pt(13))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
    tx = x + pad + (Inches(0.13) if bar else Emu(0))
    _, tf = textbox(slide, tx, y + pad - Pt(2), w - pad * 2 - Inches(0.13), h - pad * 2)
    lines = []
    if label:
        lines.append((label.upper(), {"size": label_size, "bold": True, "color": accent,
                                      "space_after": Pt(6)}))
    if body:
        for ln in ([body] if isinstance(body, str) else body):
            lines.append((ln, {"size": body_size, "color": TEXT_DIM, "space_after": Pt(5)}))
    if lines:
        write(tf, lines)
    return sh


def pill(slide, x, y, w, h, text, *, fill=PANEL, line=STROKE, color=TEXT,
         size=SZ_BODY_SM, bold=False):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    _fill(sh, fill)
    _line(sh, line, 1)
    sh.shadow.inherit = False
    try:
        sh.adjustments[0] = 0.5
    except (IndexError, ValueError):
        pass
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.1)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    write(tf, text, size=size, color=color, bold=bold, align=PP_ALIGN.CENTER, space_after=0)
    return sh


def arrow(slide, x1, y1, x2, y2, *, color=CYAN, pt=1.5, dashed=False):
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    cn.line.color.rgb = color
    cn.line.width = Pt(pt)
    ln = cn.line._get_or_add_ln()
    from lxml import etree
    ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    tail = etree.SubElement(ln, ns + "tailEnd")
    tail.set("type", "triangle")
    tail.set("w", "med")
    tail.set("len", "med")
    if dashed:
        d = etree.SubElement(ln, ns + "prstDash")
        d.set("val", "dash")
    return cn


def bignum(slide, x, y, text, *, color=CYAN, size=SZ_BIGNUM):
    _, tf = textbox(slide, x, y, Inches(1.0), Inches(0.55))
    write(tf, text, size=size, color=color, bold=True, space_after=0)


def eyebrow(slide, x, y, text, *, color=CYAN, w=Inches(6)):
    _, tf = textbox(slide, x, y, w, Inches(0.3))
    write(tf, text.upper(), size=SZ_EYEBROW, color=color, bold=True, space_after=0)


def code_block(slide, x, y, w, h, lines, *, size=Pt(12)):
    sh = rect(slide, x, y, w, h, fill=RGBColor(0x0A, 0x0D, 0x1E), line=STROKE)
    _, tf = textbox(slide, x + Inches(0.26), y + Inches(0.2), w - Inches(0.5), h - Inches(0.4))
    body = []
    for ln in lines:
        col = TEXT_DIM
        if ln.strip().startswith("#"):
            col = TEXT_MUTE
        body.append((ln, {"font": FONT_MONO, "size": size, "color": col,
                          "space_after": Pt(2), "line_spacing": 1.25}))
    write(tf, body)
    return sh


# ---------------------------------------------------------------- slide chrome

def set_bg(slide, color):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def footer(slide, number):
    hair = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, FOOTER_Y - Inches(0.16),
                                  CONTENT_W, Pt(0.75))
    _fill(hair, STROKE)
    _line(hair, None)
    hair.shadow.inherit = False

    _, tf = textbox(slide, M_L, FOOTER_Y, Inches(4), Inches(0.24))
    write(tf, FOOTER_TEXT, size=SZ_FOOTER, color=TEXT_MUTE, bold=True, space_after=0)

    _, tf = textbox(slide, W - M_R - Inches(1.2), FOOTER_Y, Inches(1.2), Inches(0.24))
    write(tf, str(number), size=SZ_FOOTER, color=TEXT_MUTE,
          align=PP_ALIGN.RIGHT, space_after=0)


def title(slide, text, *, eyebrow_text=None, accent=CYAN):
    y = TITLE_Y
    if eyebrow_text:
        eyebrow(slide, M_L, y - Inches(0.3), eyebrow_text, color=accent)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y + Inches(0.06), Pt(4), Inches(0.44))
    _fill(bar, accent)
    _line(bar, None)
    bar.shadow.inherit = False
    _, tf = textbox(slide, M_L + Inches(0.2), y, CONTENT_W - Inches(0.2), Inches(0.62))
    write(tf, text, size=SZ_TITLE, color=TEXT, bold=True, space_after=0, line_spacing=1.0)


def subtitle(slide, text, *, y=None, color=TEXT_DIM, size=SZ_SUB, w=None):
    y = y or (TITLE_Y + Inches(0.62))
    _, tf = textbox(slide, M_L + Inches(0.2), y, w or (CONTENT_W - Inches(0.2)), Inches(0.5))
    write(tf, text, size=size, color=color, space_after=0)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


class Deck:
    """Thin wrapper that keeps slide numbering and chrome automatic."""

    def __init__(self, prs):
        self.prs = prs
        self.blank = prs.slide_layouts[6]
        self.n = 0

    def slide(self, *, bg=BG, chrome=True):
        s = self.prs.slides.add_slide(self.blank)
        self.n += 1
        set_bg(s, bg)
        if chrome:
            footer(s, self.n)
        return s
