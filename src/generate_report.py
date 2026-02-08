from pathlib import Path
import pandas as pd

from pylatex import (
    Document, Section, Subsection, Command, Figure, LongTable, NoEscape
)
from pylatex.utils import bold

# -----------------------------
# Paths
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

EXCEL_PATH = DATA_DIR / "force_table.xlsx"
BEAM_IMAGE_PATH = DATA_DIR / "beam.png"

# -----------------------------
# Load data
# -----------------------------
df = pd.read_excel(EXCEL_PATH)

x = df["x"].tolist()
shear = df["Shear force"].tolist()
moment = df["Bending Moment"].tolist()

def tikz_coords(x, y):
    return " ".join(f"({xi},{yi})" for xi, yi in zip(x, y))

shear_coords = tikz_coords(x, shear)
moment_coords = tikz_coords(x, moment)

# -----------------------------
# Create document
# -----------------------------
doc = Document()

# Required packages for TikZ and plots
doc.packages.append(NoEscape(r"\usepackage{tikz}"))
doc.packages.append(NoEscape(r"\usepackage{pgfplots}"))
doc.preamble.append(NoEscape(r"\pgfplotsset{compat=newest}"))

# Title page
doc.preamble.append(Command("title", "Engineering Report: Shear Force and Bending Moment Diagrams"))
doc.preamble.append(Command("author", "Sanskriti Singh"))
doc.preamble.append(Command("date", NoEscape(r"\today")))
doc.append(NoEscape(r"\maketitle"))
doc.append(NoEscape(r"\newpage"))

# Table of contents
doc.append(NoEscape(r"\tableofcontents"))
doc.append(NoEscape(r"\newpage"))

# -----------------------------
# Introduction
# -----------------------------
with doc.create(Section("Introduction")):
    doc.append(
        "This report presents the shear force and bending moment analysis "
        "of a simply supported beam. The report is generated automatically "
        "using Python and PyLaTeX, with force data read from an Excel file."
    )

# -----------------------------
# Beam description
# -----------------------------
with doc.create(Section("Beam Description")):
    with doc.create(Figure(position="h!")) as fig:
        fig.add_image(str(BEAM_IMAGE_PATH), width=NoEscape(r"0.8\textwidth"))
        fig.add_caption("Simply Supported Beam")

# -----------------------------
# Data source
# -----------------------------
with doc.create(Section("Data Source")):
    doc.append(
        "The force values used for analysis are read directly from the "
        "provided Excel file containing shear force and bending moment data "
        "at discrete positions along the beam."
    )

# -----------------------------
# Input data table
# -----------------------------
with doc.create(Section("Input Force Data")):
    table = LongTable("|c|c|c|")
    table.add_hline()
    table.add_row(["x (m)", "Shear Force (kN)", "Bending Moment (kNm)"])
    table.add_hline()

    for _, row in df.iterrows():
        table.add_row([row["x"], row["Shear force"], row["Bending Moment"]])

    table.add_hline()
    doc.append(table)

# -----------------------------
# Analysis
# -----------------------------
with doc.create(Section("Analysis")):

    # Shear Force Diagram
    doc.append(NoEscape(r"""
\subsection*{Shear Force Diagram}
\begin{center}
\begin{tikzpicture}
\begin{axis}[
    xlabel={Beam Length (m)},
    ylabel={Shear Force (kN)},
    grid=both,
    width=12cm,
    height=7cm,
    axis lines=middle
]
\addplot[thick, blue, mark=*] coordinates {
""" + shear_coords + r"""
};
\end{axis}
\end{tikzpicture}
\end{center}
"""))

    # Bending Moment Diagram
    doc.append(NoEscape(r"""
\subsection*{Bending Moment Diagram}
\begin{center}
\begin{tikzpicture}
\begin{axis}[
    xlabel={Beam Length (m)},
    ylabel={Bending Moment (kNm)},
    grid=both,
    width=12cm,
    height=7cm,
    axis lines=middle
]
\addplot[thick, red, mark=*] coordinates {
""" + moment_coords + r"""
};
\end{axis}
\end{tikzpicture}
\end{center}
"""))

# -----------------------------
# Summary
# -----------------------------
with doc.create(Section("Summary")):
    doc.append(
        "A Shear Force Diagram (SFD) is a graphical representation that shows "
        "how internal shear force varies along the length of a beam under applied loads. "
        "A Bending Moment Diagram (BMD) illustrates how internal bending moment varies "
        "along the beam, indicating regions of maximum bending."
    )

# -----------------------------
# Generate PDF
# -----------------------------
OUTPUT_DIR.mkdir(exist_ok=True)
doc.generate_pdf(
    filepath=str(OUTPUT_DIR / "final_report"),
    compiler="pdflatex",
    clean_tex=False,
    compiler_args=["-interaction=nonstopmode"]
)