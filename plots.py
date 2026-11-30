"""Simple offline figures for environments without Matplotlib."""
from html import escape
from itertools import cycle

from IPython.display import SVG, display
import numpy as np


def plot(title, xlabel, ylabel, series, *, scatter=False, width=690):
    colors = cycle(("#1d4ed8", "#b45309", "#047857", "#7e22ce", "#b91c1c", "#475569"))
    height, left, top, right, bottom = 350, 75, 42, width - 160, 290
    series = [(label, np.asarray(x), np.asarray(y)) for label, x, y in series]
    x_min = min(x.min() for _, x, _ in series)
    x_max = max(x.max() for _, x, _ in series)
    y_min = min(y.min() for _, _, y in series)
    y_max = max(y.max() for _, _, y in series)
    x_pad = (x_max - x_min or 1) * 0.04
    y_pad = (y_max - y_min or 1) * 0.08
    x_min, x_max = x_min - x_pad, x_max + x_pad
    y_min, y_max = y_min - y_pad, y_max + y_pad

    def sx(x):
        return left + (x - x_min) * (right - left) / (x_max - x_min)

    def sy(y):
        return bottom - (y - y_min) * (bottom - top) / (y_max - y_min)

    def label(x, y, content, anchor="middle", extra=""):
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{escape(str(content))}</text>'

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" role="img">',
        f'<title>{escape(title)}</title><rect width="100%" height="100%" fill="white"/>',
        '<g font-family="sans-serif" font-size="12" fill="#172033">',
        label((left + right) / 2, 23, title, extra='font-size="15" font-weight="bold"'),
        label((left + right) / 2, 333, xlabel),
        label(16, (top + bottom) / 2, ylabel, extra=f'transform="rotate(-90 16 {(top+bottom)/2})"'),
    ]
    for y in np.linspace(y_min + y_pad, y_max - y_pad, 5):
        position = sy(y)
        parts.extend([
            f'<path d="M {left} {position} H {right}" stroke="#e2e8f0"/>',
            label(left - 7, position + 4, f"{y:.3g}", "end"),
        ])
    for x in np.linspace(x_min + x_pad, x_max - x_pad, 5):
        parts.append(label(sx(x), bottom + 18, f"{x:.3g}"))
    parts.append(f'<path d="M {left} {top} V {bottom} H {right}" fill="none" stroke="#64748b"/>')
    for index, (name, x, y) in enumerate(series):
        color = next(colors)
        if scatter:
            parts.extend(
                f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2" fill="{color}" opacity=".6"/>'
                for a, b in zip(sx(x), sy(y))
            )
        else:
            points = " ".join(f"{a:.1f},{b:.1f}" for a, b in zip(sx(x), sy(y)))
            parts.append(f'<polyline points="{points}" stroke="{color}" stroke-width="2" fill="none"/>')
        if name:
            parts.append(label(right + 12, top + 16 * (index + 1), name, "start", f'fill="{color}"'))
    display(SVG("".join(parts) + "</g></svg>"))


def table(headers, rows):
    from IPython.display import HTML

    def cells(values, tag):
        return "".join(
            f"<{tag}>{escape(format(value, '.4g') if isinstance(value, (float, np.floating)) else str(value))}</{tag}>"
            for value in values
        )

    body = "".join("<tr>" + cells(row, "td") + "</tr>" for row in rows)
    display(HTML("<table><thead><tr>" + cells(headers, "th") + "</tr></thead><tbody>" + body + "</tbody></table>"))
