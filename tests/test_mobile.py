"""Phone layout: every figure a page shows has a portrait twin drawn for a narrow screen, the pages offer it through
<picture>, each figure has its folded text equivalent, and no table on a reader-facing page is wider than three columns.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import glob
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mobile_pictures  # noqa: E402

FOLDERS = ("guide/assets/banner", "guide/assets/diagrams")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def shown_figures():
    out = set()
    for page in mobile_pictures.pages():
        out.update(os.path.basename(x) for x in re.findall(r'(?:!\[[^\]]*\]\(|src=")([\w./-]+\.svg)', read(page)))
    return out


class PhoneTwinsTest(unittest.TestCase):
    def test_every_shown_figure_has_a_phone_twin(self):
        shown = shown_figures()
        self.assertTrue(shown)
        for folder in FOLDERS:
            for svg in sorted(glob.glob(os.path.join(ROOT, folder, "*.svg"))):
                name = os.path.basename(svg)
                if "-mobile" in name:
                    self.assertTrue(os.path.exists(svg.replace("-mobile", "")), "phone twin without desktop figure: " + name)
                elif name in shown:
                    self.assertTrue(os.path.exists(os.path.join(ROOT, folder, mobile_pictures.twin(name))),
                                    "no phone twin for " + name)

    def test_twins_are_portrait_480_wide_with_readable_text(self):
        twins = sorted(glob.glob(os.path.join(ROOT, "guide/assets/*/*-mobile.*.svg")))
        self.assertTrue(twins)
        for svg in twins:
            raw = read(svg)
            m = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)[ ,]+([0-9.]+)', raw)
            self.assertTrue(m, "no viewBox: " + svg)
            w, h = float(m.group(1)), float(m.group(2))
            self.assertLessEqual(w, 480.5, os.path.basename(svg))
            self.assertGreater(h, w, os.path.basename(svg) + " is not portrait")
            sizes = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw)]
            # 15 units at 480 wide are 12.2 px when the figure is shown 390 px wide
            self.assertGreaterEqual(min(sizes), 15, os.path.basename(svg) + " has text below 15 units")

    def test_twins_carry_the_desktop_title_and_description(self):
        for svg in sorted(glob.glob(os.path.join(ROOT, "guide/assets/*/*-mobile.*.svg"))):
            desk = svg.replace("-mobile", "")
            for tag in ("title", "desc"):
                a = re.search(r"<%s\b[^>]*>(.*?)</%s>" % (tag, tag), read(svg), re.S).group(1)
                b = re.search(r"<%s\b[^>]*>(.*?)</%s>" % (tag, tag), read(desk), re.S).group(1)
                self.assertEqual(a, b, "%s differs in %s" % (tag, os.path.basename(svg)))


class PhonePagesTest(unittest.TestCase):
    def test_pages_offer_the_phone_twin_and_sources_exist(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/mobile_pictures.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_twin_names(self):
        self.assertEqual(mobile_pictures.twin("a/b/x.en.svg"), "a/b/x-mobile.en.svg")
        self.assertEqual(mobile_pictures.twin("x.svg"), "x-mobile.svg")

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = os.path.join(ROOT, "guide", "EVIDENCE.md")
        line = '![a "b" & c](assets/diagrams/claimed-vs-shown.en.svg)'
        once = mobile_pictures.to_picture(line, page)
        self.assertIn('srcset="assets/diagrams/claimed-vs-shown-mobile.en.svg"', once)
        self.assertIn('alt="a &quot;b&quot; &amp; c"', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        self.assertEqual(mobile_pictures.to_picture("![x](assets/diagrams/none.en.svg)", page),
                         "![x](assets/diagrams/none.en.svg)")

    def test_figure_descriptions_equal_the_svg_desc(self):
        blocks = 0
        for page in mobile_pictures.pages():
            if not mobile_pictures.described(page):
                continue
            text = read(page)
            for line in text.split("\n"):
                if not mobile_pictures.FIG_LINE.fullmatch(line):
                    continue
                src, alt = mobile_pictures.figure_of(line)
                desc = mobile_pictures.svg_desc(os.path.join(os.path.dirname(page), src))
                tail = text.split(line, 1)[1]
                m = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>",
                             tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(m, "no description under %s in %s" % (src, page))
                    self.assertEqual(mobile_pictures.unescape_text(m.group(2)), desc)
                    self.assertEqual(m.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
        self.assertGreater(blocks, 0)

    def test_archive_is_not_a_page(self):
        self.assertFalse(any("archive" in str(p) for p in mobile_pictures.pages()))

    def test_tables_fit_a_phone(self):
        """Wide tables were narrowed for a 390 px screen; a table of more than three columns scrolls sideways there."""
        for page in mobile_pictures.pages():
            in_code = False
            for n, line in enumerate(read(page).split("\n"), 1):
                if line.startswith("```"):
                    in_code = not in_code
                if in_code or not re.match(r"^\|-", line):
                    continue
                cols = line.strip().strip("|").count("|") + 1
                self.assertLessEqual(cols, 3, "%s:%d has a %d-column table" % (os.path.relpath(page, ROOT), n, cols))


if __name__ == "__main__":
    unittest.main()
