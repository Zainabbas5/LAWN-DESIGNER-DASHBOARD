#!/usr/bin/env bash
# build.sh — compile the Lawn Designer Dashboard FYP documentation
#
# Requirements:
#   latexmk + xelatex  (TeX Live 2022+ or MiKTeX 23+)
#   plantuml           (optional — diagram rendering, skip if absent)
#
# Usage:
#   bash build.sh
#
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "╔══════════════════════════════════════════════════════╗"
echo "║   Lawn Designer Dashboard — Documentation Builder   ║"
echo "╚══════════════════════════════════════════════════════╝"
echo ""

# Create output directories if they don't exist
mkdir -p diagrams/out output

# ── 1. Render PlantUML diagrams ──────────────────────────────────────────────
echo "Step 1 — PlantUML diagram rendering"
if command -v plantuml &>/dev/null; then
  if ls diagrams/*.puml 1>/dev/null 2>&1; then
    echo "  Rendering *.puml → diagrams/out/ ..."
    plantuml -tpdf -o "$SCRIPT_DIR/diagrams/out" diagrams/*.puml
    echo "  Done."
  else
    echo "  No .puml files in diagrams/ — skipping."
  fi
else
  echo "  plantuml not found in PATH."
  echo "  Tip: install with  brew install plantuml  or  choco install plantuml"
  echo "  Continuing with whatever PDFs already exist in diagrams/out/ ..."
fi

echo ""

# ── 2. Compile with xelatex via latexmk ─────────────────────────────────────
echo "Step 2 — LaTeX compilation (xelatex)"
echo "  Running latexmk -xelatex main.tex ..."
latexmk \
  -xelatex \
  -interaction=nonstopmode \
  -halt-on-error \
  -synctex=1 \
  -file-line-error \
  main.tex
echo "  Compilation successful."

echo ""

# ── 3. Copy the final PDF to output/ ────────────────────────────────────────
echo "Step 3 — Copying output"
cp main.pdf output/LawnDesigner_P2_Documentation.pdf
echo ""
echo "  ✓  output/LawnDesigner_P2_Documentation.pdf"
echo ""
echo "Build complete."
