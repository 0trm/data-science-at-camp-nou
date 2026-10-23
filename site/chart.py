# Fig. 6 redrawn for the page: the README's Excel chart, as lines that follow the page's theme.
# The values are traced from images/a-simplified-graph-explaining-the-problem-smartbooking-solves.webp,
# one per day, as a percent of the plot's height; the graph is simplified and has no scale, so they are its shape, not data.

# %%
DAYS = list(range(-61, 1))  # days before the match; 0 is match day
SERIES = {
    "sold": [
        3.3, 12.0, 14.0, 14.9, 15.3, 15.8, 16.2, 16.9, 17.1, 17.6, 18.2, 18.7, 18.9, 19.3, 19.6, 19.6,
        *[19.8] * 27, *[20.0] * 8, 20.7, 29.3, 31.6, 32.7, 34.0, 38.0, 43.8, 50.0, 55.3, 62.4, 67.8,
    ],
    "released": [
        19.3, 19.3, 19.6, 19.6, 19.6, 19.6, 19.8, 19.8, 19.8, 20.0, 20.0, 20.2, 20.2, 20.4, 20.7, 20.9, 20.9,
        20.9, 21.1, 21.3, 21.3, 21.6, 21.6, 21.8, 22.0, 22.0, 22.2, 22.2, 22.4, 22.7, 22.9, 22.9, 23.3, 23.3,
        23.6, 23.8, 24.0, 24.2, 24.2, 24.4, 24.4, 24.4, 24.7, 25.1, 25.3, 25.6, 26.0, 26.2, 26.4, 26.9, 27.6,
        28.2, 28.9, 30.0, 30.9, 32.2, 35.8, 40.4, 52.7, 59.3, 68.7, 84.7,
    ],
    "model": [
        *[55.6] * 57, 56.0, 62.4, 68.7, 80.0, 91.3,
    ],
}
assert all(len(values) == len(DAYS) for values in SERIES.values())
GRID = [0, 22.2, 44.4, 66.7, 88.9]  # the base line and the four lines above it, in percent of the plot's height
# Each line's name sits on the flat stretch, where the lines are far apart: (series, day, height, above or below the line)
LABELS = [
    ("model", -60, 55.6, "above", "Predictive model"),
    ("released", -40, 25.8, "above", "Seats released"),
    ("sold", -40, 18.4, "below", "Seats sold"),
]


def x(day):
    return (day + 61) / 61 * 100


def y(height):
    return 100 - height


# %%
def fig6():
    # The SVG stretches to the plot's box, so its units are percent of it; the text is HTML, so it keeps its size on phones
    grid = "".join(
        f'<line class="{"base" if s == 0 else "grid"}" x1="0" x2="100" y1="{y(s):.2f}" y2="{y(s):.2f}"/>'
        for s in GRID
    )
    lines = "".join(
        f'<polyline class="{name}" points="{" ".join(f"{x(d):.2f},{y(v):.2f}" for d, v in zip(DAYS, values))}"/>'
        for name, values in SERIES.items()
    )
    xticks = "".join(f'<span class="x" style="left:{x(-d):.2f}%">{d}</span>' for d in range(60, -1, -10))
    labels = "".join(
        f'<span class="lab {name} {side}" style="left:{x(d):.2f}%;top:{y(s):.2f}%">{text}</span>'
        for name, d, s, side, text in LABELS
    )
    summary = (
        "Line chart of seats over the 61 days before a match. Seats released and seats sold stay low and close "
        "together until ten days before, then climb steeply, and on match day more seats have been released than "
        "sold. The predictive model expects most of the released seats from the start, and rises with them."
    )
    return (
        '<div class="chart">'
        '<p class="title">Seats sold vs. seats released, cumulative</p>'
        f'<div class="plot"><svg viewBox="0 0 100 100" preserveAspectRatio="none" role="img" aria-label="{summary}">'
        f"{grid}{lines}</svg>{xticks}{labels}</div>"
        '<p class="xtitle">Days before the match</p>'
        "</div>"
    )
