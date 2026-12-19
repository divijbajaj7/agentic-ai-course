"""Shared slide helpers for the Week 11 deck."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (BG_DEEP, CYAN, PANEL, STROKE, TEXT, TEXT_DIM, TEXT_MUTE, M_L, W, M_R,
                   BODY_Y, CONTENT_W, SZ_BODY, SZ_BODY_SM, SZ_DIVIDER, SZ_SUB, SZ_HERO, SZ_EYEBROW,
                   STROKE_HI, eyebrow, label, rect, textbox, write, _fill, _line)


def divider(deck, number, kicker, heading, blurb, accent=CYAN):
    s = deck.slide(bg=BG_DEEP)
    _, tf = textbox(s, M_L, Inches(2.55), Inches(2), Inches(0.5))
    write(tf, number, size=Pt(64), color=accent, bold=True, space_after=0, line_spacing=1.0)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, Inches(3.42), Inches(1.1), Pt(3))
    _fill(bar, accent); _line(bar, None); bar.shadow.inherit = False
    _, tf = textbox(s, M_L, Inches(3.7), Inches(11), Inches(0.9))
    write(tf, heading, size=SZ_DIVIDER, color=TEXT, bold=True, space_after=0, line_spacing=1.0)
    _, tf = textbox(s, M_L, Inches(4.72), Inches(9.4), Inches(0.9))
    write(tf, blurb, size=SZ_SUB, color=TEXT_DIM, space_after=0)
    eyebrow(s, M_L, Inches(2.2), kicker, color=TEXT_MUTE)
    return s


def bullets(s, x, y, w, items, *, accent=CYAN, size=SZ_BODY, step=Inches(0.5)):
    for t in items:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, x, y + Inches(0.1), Pt(5), Pt(5))
        _fill(d, accent); _line(d, None); d.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.32), y - Inches(0.02), w - Inches(0.32), step + Inches(0.2))
        write(tf, t, size=size, color=TEXT_DIM, space_after=0)
        y += step
    return y


def band(s, y, text, *, accent=CYAN, h=Inches(0.7), size=SZ_BODY):
    """The full-width takeaway strip at the foot of a slide."""
    rect(s, M_L, y, CONTENT_W, h, fill=BG_DEEP, line=accent)
    _, tf = textbox(s, M_L + Inches(0.3), y + Inches(0.18), CONTENT_W - Inches(0.6), h - Inches(0.2))
    write(tf, text, size=size, color=accent, bold=True, space_after=0)


def title_slide(deck, kicker, hero, sub, lines, accent):
    s = deck.slide(bg=BG_DEEP, chrome=False)
    for r in range(4):
        for c in range(9):
            d = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(8.9) + c * Inches(0.42),
                                   Inches(0.75) + r * Inches(0.42), Pt(5), Pt(5))
            _fill(d, accent if (r + c) % 5 == 0 else STROKE_HI); _line(d, None)
            d.shadow.inherit = False
    eyebrow(s, M_L, Inches(2.28), kicker, color=accent)
    _, tf = textbox(s, M_L, Inches(2.72), Inches(10.6), Inches(2.0))
    write(tf, [hero, (sub, {"color": TEXT_DIM})], size=SZ_HERO, color=TEXT, bold=True,
          space_after=Pt(2), line_spacing=1.06)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, Inches(5.02), Inches(1.6), Pt(3))
    _fill(bar, accent); _line(bar, None); bar.shadow.inherit = False
    _, tf = textbox(s, M_L, Inches(5.36), Inches(9.8), Inches(1.0))
    write(tf, lines, size=SZ_SUB, color=TEXT_DIM, space_after=Pt(6))
    return s


def qna(deck, lines, seeds, accent):
    s = deck.slide(bg=BG_DEEP, chrome=False)
    _, tf = textbox(s, M_L, Inches(2.5), Inches(10.5), Inches(1.2))
    write(tf, "Questions", size=Pt(52), color=TEXT, bold=True, space_after=0)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, Inches(3.8), Inches(1.6), Pt(3))
    _fill(bar, accent); _line(bar, None); bar.shadow.inherit = False
    _, tf = textbox(s, M_L, Inches(4.14), Inches(9.8), Inches(1.2))
    write(tf, lines, size=SZ_SUB, color=TEXT_DIM, space_after=Pt(8))
    from theme import cols
    xs, w = cols(3, gap=Inches(0.3))
    for x, q in zip(xs, seeds):
        rect(s, x, Inches(5.7), w, Inches(0.82), fill=PANEL, line=STROKE)
        _, tf = textbox(s, x + Inches(0.24), Inches(5.9), w - Inches(0.48), Inches(0.5))
        write(tf, q, size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)
    return s
