from pathlib import Path
import ast
import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "covid19_analysis.ipynb"

if __name__ == "__main__":
    nb = nbformat.read(NOTEBOOK, as_version=4)
    nbformat.validate(nb)
    for i, cell in enumerate(nb.cells):
        if cell.cell_type == "code" and cell.source.strip():
            try:
                ast.parse(cell.source)
            except SyntaxError as exc:
                raise SystemExit(f"Cell {i}: {exc}")
    print(f"Notebook valid: {len(nb.cells)} cells")
