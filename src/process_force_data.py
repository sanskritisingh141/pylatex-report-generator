import pandas as pd
from pathlib import Path

# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXCEL_PATH = PROJECT_ROOT / "data" / "force_table.xlsx"

def load_data():
    df = pd.read_excel(EXCEL_PATH)
    return df

def extract_arrays(df):
    x = df["x"].tolist()
    shear = df["Shear force"].tolist()
    moment = df["Bending Moment"].tolist()
    return x, shear, moment

def generate_tikz_coords(x, y):
    return " ".join(f"({xi},{yi})" for xi, yi in zip(x, y))

if __name__ == "__main__":
    print("Reading Excel from:", EXCEL_PATH)

    df = load_data()
    x, shear, moment = extract_arrays(df)

    print("\nx coordinates:", x)
    print("Shear force values:", shear)
    print("Bending moment values:", moment)

    print("\nTikZ Shear Coordinates:")
    print(generate_tikz_coords(x, shear))

    print("\nTikZ Moment Coordinates:")
    print(generate_tikz_coords(x, moment))
