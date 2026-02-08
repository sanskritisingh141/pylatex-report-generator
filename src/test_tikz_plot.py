from pathlib import Path
import pandas as pd

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXCEL_PATH = PROJECT_ROOT / "data" / "force_table.xlsx"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

# Load data
df = pd.read_excel(EXCEL_PATH)

x = df["x"].tolist()
shear = df["Shear force"].tolist()
moment = df["Bending Moment"].tolist()

def generate_tikz_coords(x, y):
    return " ".join(f"({xi},{yi})" for xi, yi in zip(x, y))

shear_coords = generate_tikz_coords(x, shear)
moment_coords = generate_tikz_coords(x, moment)

latex_content = rf"""
\documentclass{{article}}

\usepackage{{tikz}}
\usepackage{{pgfplots}}
\pgfplotsset{{compat=newest}}
\usepackage[margin=1in]{{geometry}}

\begin{{document}}

\section*{{Shear Force Diagram}}

\begin{{center}}
\begin{{tikzpicture}}
\begin{{axis}}[
    xlabel={{Beam Length (m)}},
    ylabel={{Shear Force (kN)}},
    grid=both,
    width=12cm,
    height=7cm,
    axis lines=middle,
    legend style={{at={{(1.02,1)}}, anchor=north west}}
]
\addplot[thick, blue, mark=*] coordinates {{
    {shear_coords}
}};
\legend{{Shear Force}}
\end{{axis}}
\end{{tikzpicture}}
\end{{center}}

\vspace{{1cm}}

\section*{{Bending Moment Diagram}}

\begin{{center}}
\begin{{tikzpicture}}
\begin{{axis}}[
    xlabel={{Beam Length (m)}},
    ylabel={{Bending Moment (kNm)}},
    grid=both,
    width=12cm,
    height=7cm,
    axis lines=middle,
    legend style={{at={{(1.02,1)}}, anchor=north west}}
]
\addplot[thick, red, mark=*] coordinates {{
    {moment_coords}
}};
\legend{{Bending Moment}}
\end{{axis}}
\end{{tikzpicture}}
\end{{center}}

\end{{document}}
"""

# Write LaTeX file
tex_path = OUTPUT_DIR / "test_sfd_bmd.tex"
with open(tex_path, "w", encoding="utf-8") as f:
    f.write(latex_content)

print("LaTeX file generated at:", tex_path)
