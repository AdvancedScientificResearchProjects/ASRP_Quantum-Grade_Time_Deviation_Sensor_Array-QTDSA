#!/usr/bin/env python3
"""Draws the showcase diagrams (EN and RU twins) with the numbers from tools/facts.py.

    python3 tools/build_visuals.py

Writes guide/assets/banner/hero-banner.{en,ru}.svg and guide/assets/diagrams/*.{en,ru}.svg, and next to each
its phone twin NAME-mobile.{en,ru}.svg (portrait, 480 units wide, same labels and numbers, text >= 15 units).
Every label is checked against its box before writing: the build aborts when a label would not fit
(estimated width) or when a font is smaller than 12 px. Standard library only.
"""
import os
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts as factsmod  # noqa: E402

ROOT = factsmod.ROOT
FONT = "'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
MIN_FONT = 12
CHAR_W = 0.56  # average glyph width in em for the sans stack (conservative)


class Fit(Exception):
    pass


class Svg:
    def __init__(self, w, h, title, desc):
        self.w, self.h = w, h
        self.title, self.desc = title, desc
        self.parts = []

    def rect(self, x, y, w, h, fill, stroke=None, rx=12, sw=1.6):
        s = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else ""
        self.parts.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>'
                          % (x, y, w, h, rx, fill, s))

    def text(self, x, y, s, size, fill, weight=400, anchor="start", label="", box_w=None):
        if size < MIN_FONT:
            raise Fit("font %s < %s in %r" % (size, MIN_FONT, s))
        if box_w is not None and len(s) * size * CHAR_W > box_w:
            raise Fit("label does not fit (%d px > %d px): %r" % (len(s) * size * CHAR_W, box_w, s))
        self.parts.append('<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" font-weight="%s" '
                          'text-anchor="%s">%s</text>' % (x, y, FONT, size, fill, weight, anchor, escape(s)))

    def line(self, x1, y1, x2, y2, stroke="#6f9bff", sw=2):
        self.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" '
                          'marker-end="url(#arr)"/>' % (x1, y1, x2, y2, stroke, sw))

    def render(self):
        head = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
                'role="img" aria-labelledby="t d">' % (self.w, self.h, self.w, self.h))
        defs = ("<defs><marker id='arr' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' "
                "orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='#8ea0d6'/></marker>"
                "<linearGradient id='bg' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#070b18'/>"
                "<stop offset='1' stop-color='#0d1530'/></linearGradient></defs>")
        return ('%s<title id="t">%s</title><desc id="d">%s</desc>%s<rect width="%d" height="%d" rx="18" '
                'fill="url(#bg)"/>\n%s\n</svg>\n'
                % (head, escape(self.title), escape(self.desc), defs, self.w, self.h, "\n".join(self.parts)))


def write(rel, svg):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg.render())


def hero_content(F, lang):
    """Title, description and every label of the hero banner (shared by the desktop and the phone figure)."""
    en = lang == "en"
    c = {"title": "QTDSA",
         "desc": ("Hero banner: QTDSA concept stage, %s sensor types, %s to %s channels, %s roadmap phases, none started."
                  % (F["sensor_types"], F["channels_min"], F["channels_target"], F["phases"]) if en else
                  "Баннер: QTDSA, стадия концепции, %s типа датчиков, %s–%s каналов, %s фазы дорожной карты, ни одна не начата."
                  % (F["sensor_types"], F["channels_min"], F["channels_target"], F["phases"]))}
    if en:
        c["name"] = "Quantum-Grade Time Deviation Sensor Array"
        c["status"] = "Concept stage: specification only, no hardware, firmware or data yet"
        c["chips"] = [("%s sensor types" % F["sensor_types"], "quartz, TCXO, OCXO, MCU"),
                      ("%s to %s channels" % (F["channels_min"], F["channels_target"]), "minimum to target"),
                      ("%s phases, none started" % F["phases"], "roadmap"),
                      ("Concept / design", "status")]
    else:
        c["name"] = "Массив сенсоров отклонения времени квантового класса"
        c["status"] = "Стадия концепции: только ТЗ, без оборудования и данных"
        c["chips"] = [("%s типа датчиков" % F["sensor_types"], "кварц, TCXO, OCXO, MCU"),
                      ("%s–%s каналов" % (F["channels_min"], F["channels_target"]), "минимум–цель"),
                      ("%s фазы, ни одна не начата" % F["phases"], "дорожная карта"),
                      ("Концепция / проект", "статус")]
    return c


def hero(F, lang):
    c = hero_content(F, lang)
    s = Svg(1200, 300, c["title"], c["desc"])
    s.text(48, 100, "QTDSA", 48, "#e6ecff", 800, box_w=520)
    s.text(48, 146, c["name"], 22, "#8ea0d6", 500, box_w=1100)
    s.text(48, 176, c["status"], 16, "#4ecdc4", 600, box_w=1100)
    for i, (big, small) in enumerate(c["chips"]):
        x = 48 + i * 280
        s.rect(x, 210, 256, 64, "#0b1430", "#6f9bff", rx=12)
        s.text(x + 16, 238, big, 16, "#e6ecff", 700, box_w=232)
        s.text(x + 16, 260, small, 13, "#8ea0d6", 400, box_w=232)
    write("guide/assets/banner/hero-banner.%s.svg" % lang, s)


def chain_content(F, lang):
    """Title, description and every label of the measurement chain (shared by the desktop and the phone figure)."""
    en = lang == "en"
    return {
        "title": "Measurement chain" if en else "Цепочка измерения",
        "desc": ("Measurement chain: oscillators, FPGA and TDC core, delay compensation, metrics; reference clocks feed the core."
                 if en else
                 "Цепочка измерения: осцилляторы, ядро FPGA и TDC, компенсация задержек, метрики; эталоны питают ядро."),
        "cols": [
            ("Oscillators" if en else "Осцилляторы",
             ["quartz, TCXO, OCXO" if en else "кварц, TCXO, OCXO", "MCU: experimental" if en else "MCU: экспериментально"]),
            ("Measurement core" if en else "Ядро измерения",
             ["FPGA + TDC" if en else "FPGA + TDC", "resolution ≤ %s–%s ps" % (F["resolution_ps_min"], F["resolution_ps"]) if en else
              "разрешение ≤ %s–%s пс" % (F["resolution_ps_min"], F["resolution_ps"])]),
            ("Delay compensation" if en else "Компенсация задержек",
             ["T_corrected = T_meas −", "T_cable − T_hw − T_comm"]),
            ("Metrics" if en else "Метрики",
             ["Δf / f, Δφ(t)", "Allan deviation σ_y(τ)" if en else "девиация Аллана σ_y(τ)"]),
        ],
        "ref": ("Reference" if en else "Эталон", "GPSDO, rubidium, OCXO" if en else "GPSDO, рубидий, OCXO"),
        "note": ("Concept only: no hardware exists; this is the planned chain" if en else
                 "Только концепция: цепочка по ТЗ, оборудования нет"),
    }


def chain(F, lang):
    c = chain_content(F, lang)
    s = Svg(1200, 360, c["title"], c["desc"])
    cols = c["cols"]
    bw, gap, y, bh = 255, 36, 70, 150
    for i, (head, body) in enumerate(cols):
        x = 40 + i * (bw + gap)
        s.rect(x, y, bw, bh, "#0b1430", "#6f9bff" if i != 1 else "#34d399")
        s.text(x + 16, y + 34, head, 17, "#e6ecff", 700, box_w=bw - 32)
        for j, line in enumerate(body):
            s.text(x + 16, y + 70 + j * 26, line, 14, "#8ea0d6", 400, box_w=bw - 32)
        if i < len(cols) - 1:
            s.line(x + bw + 4, y + bh // 2, x + bw + gap - 4, y + bh // 2)
    ref_x = 40 + 1 * (bw + gap)
    s.rect(ref_x, 262, bw, 72, "#0b1430", "#ffa657")
    s.text(ref_x + 16, 292, c["ref"][0], 17, "#e6ecff", 700, box_w=bw - 32)
    s.text(ref_x + 16, 316, c["ref"][1], 14, "#8ea0d6", 400, box_w=bw - 32)
    s.line(ref_x + bw // 2, 262, ref_x + bw // 2, 224, stroke="#ffa657")
    s.text(40, 40, c["note"], 15, "#4ecdc4", 700,
           box_w=1120)
    write("guide/assets/diagrams/measurement-chain.%s.svg" % lang, s)


def claimed_content(F, lang):
    """Title, description, column heads and rows of the claimed-versus-shown table (shared by both figures)."""
    en = lang == "en"
    return {
        "title": "Claimed versus shown" if en else "Заявлено и показано",
        "desc": ("Five design claims of the README and their state in the repository: design targets, a formula, a plan and "
                 "an unasserted patent basis; nothing is measured or built." if en else
                 "Пять проектных утверждений README и их состояние в репозитории: проектные цели, формула, план и "
                 "непроверенная патентная основа; ничего не измерено и не построено."),
        "heads": (["Topic", "What the README states (claim)", "State in this repository"] if en else
                  ["Тема", "Что сказано в README (заявлено)", "Состояние в репозитории"]),
        "rows": ([
            ("Channels", "Minimum %s, target %s–%s channels" % (F["channels_min"], F["channels_target_min"], F["channels_target"]),
             "DESIGN TARGET: no hardware"),
            ("Resolution", "≤ %s–%s ps (issue template: ≤ %s ps)" % (F["resolution_ps_min"], F["resolution_ps"], F["issue_phase_ps"]),
             "NOT SHOWN: no measurement"),
            ("Delay model", "T_corrected = T_measured − T_cable − T_hw − T_comm", "FORMULA ONLY: not validated"),
            ("Roadmap", "%s phases, atomic clock integration last" % F["phases"], "PLAN ONLY: none started"),
            ("Patent basis", "No filing; none asserted in the README", "NOT ASSERTED: exploratory"),
        ] if en else [
            ("Каналы", "Минимум %s, цель %s–%s каналов" % (F["channels_min"], F["channels_target_min"], F["channels_target"]),
             "ПРОЕКТНАЯ ЦЕЛЬ: нет оборудования"),
            ("Разрешение", "≤ %s–%s пс (шаблон задачи: ≤ %s пс)" % (F["resolution_ps_min"], F["resolution_ps"], F["issue_phase_ps"]),
             "НЕ ПОКАЗАНО: нет измерений"),
            ("Модель задержек", "T_corrected = T_measured − T_cable − T_hw − T_comm", "ТОЛЬКО ФОРМУЛА: не проверена"),
            ("Дорожная карта", "%s фазы, интеграция атомных часов последней" % F["phases"], "ТОЛЬКО ПЛАН: ни одна не начата"),
            ("Патентная основа", "Заявки нет; в README не утверждается", "НЕ УТВЕРЖДАЕТСЯ: поисковое"),
        ]),
    }


def claimed(F, lang):
    c = claimed_content(F, lang)
    s = Svg(1200, 400, c["title"], c["desc"])
    heads = c["heads"]
    xs = [24, 200, 700]
    widths = [160, 480, 476]
    for x, h, w in zip(xs, heads, widths):
        s.text(x, 84, h, 14, "#4ecdc4", 700, box_w=w)
    rows = c["rows"]
    for i, (a, b, c_) in enumerate(rows):
        y = 112 + i * 56
        s.rect(16, y, 1168, 46, "#0b1430", "#6f9bff", rx=10, sw=1)
        s.text(24, y + 29, a, 15, "#e6ecff", 700, box_w=160)
        s.text(200, y + 29, b, 14, "#8ea0d6", 400, box_w=480)
        s.text(700, y + 29, c_, 14, "#ffa657", 700, box_w=476)
    write("guide/assets/diagrams/claimed-vs-shown.%s.svg" % lang, s)


# --- phone twins ----------------------------------------------------------------------------------------------
# NAME-mobile.<lang>.svg: the same title, description, labels and numbers as NAME.<lang>.svg, re-flowed into a
# portrait figure 480 units wide for a phone column (tools/mobile_pictures.py offers it below 600 px). Shown 390 px
# wide, MOBILE_MIN_FONT units are 390 / 480 * 15 = 12.2 px. Long labels are wrapped on spaces, never shrunk.
MW, MPAD = 480, 24
MOBILE_MIN_FONT = 15
WRAP_CHAR_W = 0.62  # wrapping estimate for phone figures: wider than CHAR_W, so bold Cyrillic lines stay in the frame


def mobile_svg(h, title, desc):
    return Svg(MW, h, title, desc)


def fits(s, size, width):
    return len(s) * size * WRAP_CHAR_W <= width


def wrap(s, size, width):
    """Greedy word wrap with the generator's width estimate; a single word wider than the box is a Fit error."""
    lines, cur = [], ""
    for w in s.split(" "):
        cand = (cur + " " + w).strip()
        if fits(cand, size, width):
            cur = cand
        else:
            if not cur:
                raise Fit("word does not fit the phone column (%d px): %r" % (width, w))
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def mtext(s, x, y, txt, size, fill, weight=400, width=MW - 2 * MPAD, lh=None, anchor="start"):
    """Wrapped text block; y is the first baseline. Returns the baseline after the last line plus one line step."""
    if size < MOBILE_MIN_FONT:
        raise Fit("phone figure font %s < %s in %r" % (size, MOBILE_MIN_FONT, txt))
    lh = lh or round(size * 1.35)
    for ln in wrap(txt, size, width):
        s.text(x, y, ln, size, fill, weight, anchor, box_w=width)
        y += lh
    return y


def hero_mobile(F, lang):
    c = hero_content(F, lang)
    inner = MW - 2 * MPAD

    def body(s):
        s.text(MPAD, 72, "QTDSA", 44, "#e6ecff", 800, box_w=inner)
        y = mtext(s, MPAD, 110, c["name"], 20, "#8ea0d6", 500, lh=26)
        y = mtext(s, MPAD, y + 8, c["status"], 16, "#4ecdc4", 600, lh=22)
        y += 6
        for big, small in c["chips"]:
            s.rect(MPAD, y, inner, 66, "#0b1430", "#6f9bff", rx=12)
            s.text(MPAD + 16, y + 28, big, 17, "#e6ecff", 700, box_w=inner - 32)
            s.text(MPAD + 16, y + 52, small, 15, "#8ea0d6", 400, box_w=inner - 32)
            y += 78
        return y + 12

    h = body(mobile_svg(10000, "", ""))
    s = mobile_svg(h, c["title"], c["desc"])
    body(s)
    write("guide/assets/banner/hero-banner-mobile.%s.svg" % lang, s)


def chain_mobile(F, lang):
    """Vertical chain: oscillators, core, delay compensation, metrics, top to bottom; the reference sits to the
    right of the core and feeds it, as it feeds the core from below on the desktop figure."""
    c = chain_content(F, lang)
    inner = MW - 2 * MPAD
    left_w, gap = 250, 34
    ref_w = inner - left_w - gap
    ax = MPAD + left_w // 2  # the chain's arrows run down the centre of the core box

    def body(s):
        y = mtext(s, MPAD, 42, c["note"], 15, "#4ecdc4", 700, lh=21) + 4
        for i, (head, lines) in enumerate(c["cols"]):
            w = left_w if i == 1 else inner
            bh = 40 + 24 * len(lines) + 8
            s.rect(MPAD, y, w, bh, "#0b1430", "#6f9bff" if i != 1 else "#34d399")
            s.text(MPAD + 16, y + 30, head, 17, "#e6ecff", 700, box_w=w - 32)
            for j, line in enumerate(lines):
                s.text(MPAD + 16, y + 58 + j * 24, line, 15, "#8ea0d6", 400, box_w=w - 32)
            if i == 1:
                rx = MPAD + left_w + gap
                ref_lines = wrap(c["ref"][1], 15, ref_w - 24)
                rh = 40 + 22 * len(ref_lines) + 6
                ry = y + (bh - rh) / 2
                s.rect(rx, ry, ref_w, rh, "#0b1430", "#ffa657")
                s.text(rx + 12, ry + 28, c["ref"][0], 17, "#e6ecff", 700, box_w=ref_w - 24)
                for j, line in enumerate(ref_lines):
                    s.text(rx + 12, ry + 54 + j * 22, line, 15, "#8ea0d6", 400, box_w=ref_w - 24)
                s.line(rx - 4, y + bh / 2, MPAD + left_w + 4, y + bh / 2, stroke="#ffa657")
            y += bh
            if i < len(c["cols"]) - 1:
                s.line(ax, y + 4, ax, y + 30)
                y += 34
        return y + 24

    h = body(mobile_svg(10000, "", ""))
    s = mobile_svg(h, c["title"], c["desc"])
    body(s)
    write("guide/assets/diagrams/measurement-chain-mobile.%s.svg" % lang, s)


def claimed_mobile(F, lang):
    """The five-row table becomes five cards: topic, then the claim, then the state, in the desktop colours.
    A key at the top carries the three column heads in the same colours."""
    c = claimed_content(F, lang)
    inner = MW - 2 * MPAD
    tw = inner - 32
    colours = ["#e6ecff", "#8ea0d6", "#ffa657"]

    def body(s):
        y = 38
        for h, col, wt in zip(c["heads"], colours, (700, 400, 700)):
            s.rect(MPAD, y - 13, 10, 10, col, rx=2)
            y = mtext(s, MPAD + 20, y, h, 15, "#4ecdc4", 700, width=inner - 20, lh=21)
        y += 4
        for a, b, st in c["rows"]:
            bl = wrap(b, 15, tw)
            sl = wrap(st, 15, tw)
            ch = 16 + 24 + 21 * len(bl) + 4 + 21 * len(sl) + 6
            s.rect(MPAD, y, inner, ch, "#0b1430", "#6f9bff", rx=10, sw=1)
            yy = y + 28
            s.text(MPAD + 16, yy, a, 17, colours[0], 700, box_w=tw)
            yy += 26
            for ln in bl:
                s.text(MPAD + 16, yy, ln, 15, colours[1], 400, box_w=tw)
                yy += 21
            yy += 4
            for ln in sl:
                s.text(MPAD + 16, yy, ln, 15, colours[2], 700, box_w=tw)
                yy += 21
            y += ch + 10
        return y + 10

    h = body(mobile_svg(10000, "", ""))
    s = mobile_svg(h, c["title"], c["desc"])
    body(s)
    write("guide/assets/diagrams/claimed-vs-shown-mobile.%s.svg" % lang, s)


def main():
    F = factsmod.facts()
    for lang in ("en", "ru"):
        hero(F, lang)
        chain(F, lang)
        claimed(F, lang)
        hero_mobile(F, lang)
        chain_mobile(F, lang)
        claimed_mobile(F, lang)
    print("visuals: 3 diagrams x 2 languages written, each with a phone twin")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Fit as e:
        print("FIT ERROR:", e)
        sys.exit(1)
