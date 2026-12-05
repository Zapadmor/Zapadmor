"""Render the terminal card shown at the top of the profile README.

Writes assets/terminal-dark.svg and assets/terminal-light.svg from the same content,
so both variants never drift apart. Standard library only; run locally after editing
ROWS, then commit the generated SVGs.
"""

from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"

PROMPT = "zapadmor@lab:~$"
COMMAND = "whoami"
ROWS = [
    ("role", "engineering student, work-study"),
    ("focus", "sensor perception · GNSS positioning · data pipelines"),
    ("stack", "Python · NumPy · SQL · Docker · GitHub Actions"),
    ("practice", "automated tests · CI · pinned deps · reproducible builds"),
    ("public", "DynaStasis · perception-numpy"),
    ("contact", "zapadmor.research@proton.me"),
]

PALETTES = {
    "dark": {"bg": "#0d1117", "border": "#30363d", "text": "#c9d1d9", "key": "#6e7681", "accent": "#8fa6bf"},
    "light": {"bg": "#ffffff", "border": "#d0d7de", "text": "#1f2328", "key": "#57606a", "accent": "#4a6380"},
}

FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
WIDTH, PAD_X, PAD_TOP, LINE_H, FONT_SIZE = 840, 28, 46, 26, 14
VALUE_X = PAD_X + 96  # values start at a fixed column, independent of the renderer's font


def render(p: dict) -> str:
    n_lines = len(ROWS) + 2
    height = PAD_TOP + (n_lines - 1) * LINE_H + 30
    label = "; ".join(f"{k}: {v}" for k, v in ROWS)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">',
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="8" '
        f'fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<g font-family="{FONT}" font-size="{FONT_SIZE}">',
    ]
    y = PAD_TOP
    out.append(
        f'<text x="{PAD_X}" y="{y}"><tspan fill="{p["accent"]}">{escape(PROMPT)}</tspan>'
        f'<tspan fill="{p["text"]}"> {escape(COMMAND)}</tspan></text>'
    )
    for key, value in ROWS:
        y += LINE_H
        out.append(
            f'<text x="{PAD_X}" y="{y}" fill="{p["key"]}">{escape(key)}</text>'
            f'<text x="{VALUE_X}" y="{y}" fill="{p["text"]}">{escape(value)}</text>'
        )
    y += LINE_H
    # The cursor is a glyph in the same text run, so it always sits right after the prompt.
    out.append(
        f'<text x="{PAD_X}" y="{y}"><tspan fill="{p["accent"]}">{escape(PROMPT)}</tspan>'
        f'<tspan fill="{p["text"]}" dx="{FONT_SIZE * 0.6:.1f}">▋<animate attributeName="opacity" '
        f'values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></tspan></text>'
    )
    out += ["</g>", "</svg>", ""]
    return "\n".join(out)


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for name, palette in PALETTES.items():
        path = ASSETS / f"terminal-{name}.svg"
        path.write_text(render(palette), encoding="utf-8")
        print(f"wrote {path.relative_to(ASSETS.parent)}")


if __name__ == "__main__":
    main()
