**English** · [Русский](PHONE_CHECK.ru.md)

← [Back to README](../../README.md)

# Checking on a phone: what to open and what to look at

The automated checks (`tools/mobile_pictures.py --check` and `tests/test_mobile.py`) make sure that every figure has
a phone variant and that the pages offer it. They do not replace a real phone or the GitHub app. This is a short list
for a person with a phone in hand; it takes about ten minutes.

## Where to look

1. The phone's browser, github.com.
2. The GitHub app.

In each, the light and the dark theme.

## What to open

1. The root [README.md](../../README.md): the banner and two diagrams, the quick-navigation table.
2. [guide/EVIDENCE.md](../EVIDENCE.md): the claimed-versus-shown figure and the table of claims with their source lines.
3. [guide/DESIGN.md](../DESIGN.md): the measurement chain.
4. [guide/ECOSYSTEM.md](../ECOSYSTEM.md): the data classification table.
5. The same pages in Russian.

## What to look at

- **Figures.** The portrait variant opens (cards one under another, the chain from top to bottom), not a shrunken
  desktop figure. Text reads without zooming. Nothing is cut off at the edges.
- **Tables.** None runs off the right edge of the screen. Wide tables were narrowed by putting several columns into
  one cell, separated by "·"; the words are the same.
- **Folded blocks.** "Figure description" opens on a tap and gives the figure in words.
- **Links.** The quick-navigation table leads to the right sections and pages.
- **Themes.** On the light theme the dark figures look tidy; on the dark theme they do not merge with the page.

## Known in advance

- Two code blocks on the design page (the delay formula and the planned folder tree) scroll sideways inside their own
  box. They are kept as they are: breaking them would change the text.
- The phone variants are shown below 600 px of screen width only; a tablet or a desktop gets the original figures.

## How to report a problem

A screenshot and three facts: the page, the way of viewing (browser or app), the theme.
