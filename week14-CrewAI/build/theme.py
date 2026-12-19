"""Week 14 deck theme (same as Week 11) — palette, type scale and every drawing primitive.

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

FOOTER_TEXT = "CrewAI  ·  Week 14"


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


# ---------------------------------------------------------------- shared layout

def cols(n, gap=Inches(0.32), *, total=None, left=None):
    """Left x positions and width for an n-column grid across the content area."""
    total = total if total is not None else CONTENT_W
    left = left if left is not None else M_L
    w = int((total - gap * (n - 1)) / n)
    return [left + i * (w + gap) for i in range(n)], w


def diag_box(slide, x, y, w, h, text, *, accent=CYAN, fill=PANEL, size=SZ_BODY_SM,
             bold=True, color=TEXT):
    """A centred, outlined box for hand-drawn diagrams."""
    sh = rect(slide, x, y, w, h, fill=fill, line=accent, line_pt=1.25)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    # One paragraph per line: a "\n" inside a single run breaks centring in PowerPoint.
    lines = text.split("\n") if isinstance(text, str) else text
    expanded = []                     # a (text, style) pair with "\n" becomes one paragraph per line
    for ln in lines:
        if isinstance(ln, tuple) and "\n" in ln[0]:
            expanded += [(part, ln[1]) for part in ln[0].split("\n")]
        else:
            expanded.append(ln)
    lines = expanded
    write(tf, lines, size=size, color=color, bold=bold, align=PP_ALIGN.CENTER,
          space_after=0, line_spacing=1.12)
    return sh


def label(slide, x, y, w, text, *, color=TEXT_MUTE, size=Pt(10),
          align=PP_ALIGN.CENTER, h=Inches(0.24), bold=False, italic=False):
    _, tf = textbox(slide, x, y, w, h)
    write(tf, text, size=size, color=color, align=align, space_after=0, bold=bold,
          italic=italic)


def plain_line(slide, x1, y1, x2, y2, *, color=STROKE_HI, pt=1, dashed=False):
    """A connector with no arrowhead."""
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    cn.line.color.rgb = color
    cn.line.width = Pt(pt)
    if dashed:
        from lxml import etree
        ln = cn.line._get_or_add_ln()
        ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
        d = etree.SubElement(ln, ns + "prstDash")
        d.set("val", "dash")
    return cn


def elbow_arrow(slide, points, *, color=CYAN, pt=1.5, dashed=False):
    """Multi-segment polyline; only the final segment gets the arrowhead.

    `points` is a list of (x, y) in EMU. Used for loop-back edges where a
    straight connector would cut through the diagram.
    """
    for i in range(len(points) - 1):
        (x1, y1), (x2, y2) = points[i], points[i + 1]
        if i == len(points) - 2:
            arrow(slide, x1, y1, x2, y2, color=color, pt=pt, dashed=dashed)
        else:
            plain_line(slide, x1, y1, x2, y2, color=color, pt=pt, dashed=dashed)


def loop_arrow(slide, x, y, w, h, text=None, *, color=CYAN, pt=1.5,
               drop=Inches(0.55), text_color=None):
    """A back-edge that leaves the right of a box, dips below and returns to its left.

    (x, y, w, h) is the bounding box of the run it loops around.
    """
    bottom = y + h + drop
    elbow_arrow(slide, [(x + w, y + h // 2), (x + w + Inches(0.42), y + h // 2),
                        (x + w + Inches(0.42), bottom), (x - Inches(0.42), bottom),
                        (x - Inches(0.42), y + h // 2), (x, y + h // 2)],
                color=color, pt=pt)
    if text:
        label(slide, x, bottom + Inches(0.06), w, text,
              color=text_color or color, size=Pt(11), bold=True)


def meter(slide, x, y, filled, total=5, *, color=MINT, seg_w=Inches(0.5),
          gap=Inches(0.06), thickness=Pt(6), caption=None):
    """A segmented progress/autonomy meter."""
    if caption:
        label(slide, x, y - Inches(0.3), seg_w * total + gap * (total - 1), caption,
              color=TEXT_MUTE, size=Pt(9), bold=True)
    for i in range(total):
        seg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + i * (seg_w + gap), y,
                                     seg_w, thickness)
        _fill(seg, color if i < filled else STROKE)
        _line(seg, None)
        seg.shadow.inherit = False


def table(slide, x, y, w, headers, rows, *, col_ratios=None, row_h=Inches(0.56),
          accent=CYAN, head_color=None, first_bold=True, size=SZ_BODY_SM,
          zebra=True, pad=Inches(0.22)):
    """A lightweight row-banded table. Returns the y after the last row."""
    n = len(headers)
    ratios = col_ratios or [1] * n
    tot = sum(ratios)
    widths = [int(w * r / tot) for r in ratios]
    xs, acc = [], x
    for cw in widths:
        xs.append(acc)
        acc += cw

    for cx, cw, htxt in zip(xs, widths, headers):
        label(slide, cx + pad, y, cw - pad, htxt.upper(), color=head_color or accent,
              size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    yy = y + Inches(0.34)
    for ri, row in enumerate(rows):
        if zebra and ri % 2 == 0:
            band = rect(slide, x, yy, w, row_h, fill=PANEL, line=None)
            band.line.fill.background()
        for ci, (cx, cw, cell) in enumerate(zip(xs, widths, row)):
            bold = first_bold and ci == 0
            col = TEXT if bold else TEXT_DIM
            _, tf = textbox(slide, cx + pad, yy + Inches(0.14), cw - pad * 2,
                            row_h - Inches(0.2))
            write(tf, cell, size=size, color=col, bold=bold, space_after=0,
                  line_spacing=1.12)
        yy += row_h
    return yy


def seq_diagram(slide, x, y, w, h, actors, messages, *, accent=CYAN,
                box_h=Inches(0.5), first_gap=Inches(0.46), step=Inches(0.46)):
    """Lifeline sequence diagram.

    actors:   list of (label, colour)
    messages: list of (from_idx, to_idx, text, style) where style is
              "solid" | "dashed" | "self"
    """
    n = len(actors)
    gap = Inches(0.24)
    bw = int((w - gap * (n - 1)) / n)
    centres = []
    for i, (name, col) in enumerate(actors):
        bx = x + i * (bw + gap)
        diag_box(slide, bx, y, bw, box_h, name, accent=col, fill=PANEL_HI,
                 size=SZ_BODY_SM)
        centres.append(bx + bw // 2)
        plain_line(slide, bx + bw // 2, y + box_h, bx + bw // 2, y + h,
                   color=STROKE, pt=1, dashed=True)

    yy = y + box_h + first_gap
    for k, (a, b, text, style) in enumerate(messages, 1):
        if style == "self":
            sx = centres[a]
            plain_line(slide, sx, yy, sx + Inches(0.34), yy, color=accent, pt=1.25)
            plain_line(slide, sx + Inches(0.34), yy, sx + Inches(0.34),
                       yy + Inches(0.18), color=accent, pt=1.25)
            arrow(slide, sx + Inches(0.34), yy + Inches(0.18), sx, yy + Inches(0.18),
                  color=accent, pt=1.25)
            label(slide, sx + Inches(0.46), yy - Inches(0.02), Inches(2.6),
                  f"{k}. {text}", color=TEXT_DIM, size=Pt(10), align=PP_ALIGN.LEFT)
            yy += step
            continue
        x1, x2 = centres[a], centres[b]
        dashed = style == "dashed"
        col = TEXT_MUTE if dashed else accent
        arrow(slide, x1, yy, x2, yy, color=col, pt=1.25, dashed=dashed)
        mid = (x1 + x2) // 2
        label(slide, mid - Inches(1.5), yy - Inches(0.3), Inches(3.0),
              f"{k}. {text}", color=TEXT_DIM if not dashed else TEXT_MUTE,
              size=Pt(10))
        yy += step
    return yy


def badge(slide, x, y, text, *, color=CYAN, size=Pt(9)):
    """A small outlined tag, e.g. NEW / 10 MIN."""
    w = Inches(0.26) + Inches(0.084) * len(text)
    sh = rect(slide, x, y, w, Inches(0.26), fill=None, line=color, line_pt=1)
    try:
        sh.adjustments[0] = 0.5
    except (IndexError, ValueError):
        pass
    tf = sh.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    write(tf, text.upper(), size=size, color=color, bold=True, align=PP_ALIGN.CENTER,
          space_after=0)
    return sh
