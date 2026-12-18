# Paper explorer

Open `index.html` directly in a browser, or serve the repository root with
`python -m http.server 8000` and visit `http://localhost:8000/paper-explorer/`.
The same directory runs on GitHub Pages. No build, API, external fonts, or network
requests are needed to use the explorer. PDF and bibliography links open their sources.

The interaction model and canvas projection adapt the author's
[Finite Response Kernels explorer](https://jonland82.github.io/finite-response-kernels/paper-explorer/).
The visual design follows this repository's landing page.

- `papers.js`: five curated manuscript summaries, fourteen selected equations,
  ten bibliography entries, citation edges, and ten pair explanations.
- `app.js`: selection, reading tabs, search, pair comparisons, filters, matrix,
  clipboard actions, and URL bookmarks.
- `map.js`: canvas perspective projection, pointer and keyboard interaction,
  collision-aware labels, and accessible node buttons.
- `style.css`: responsive layout using the landing page's colors and typography.
- `math.js`: bundled native MathML. Its optional generator is `build_math.py`
  (`pip install latex2mathml`; then `python paper-explorer/build_math.py`).

## Updating the collection

Summaries, equations, bibliographies, and pair explanations are editorial and
should be checked against the manuscripts when those change. Positions are
arranged for readability; spatial distance is not a similarity measurement.
Citation arrows run from the citing work to the cited work. Outside sources
are a selected bibliography, and the graph does not imply citations among them.

Recompute vocabulary similarities after editing a manuscript:

```sh
python paper-explorer/similarity.py
```

The generator uses only the Python standard library. `scores.json` records the
method, manuscript order, token counts, and hashes of UTF-8 source text after
universal newline normalization. `scores.js` bundles the matrix for offline use.

Scores use cosine similarity of sublinear TF-IDF vectors. The generator excludes
the preamble, bibliography, math, drawings, tables, centered blocks, common
English words, and LaTeX commands. It retains prose command arguments and applies
no stemming. Similarity measures shared vocabulary, not mathematical dependence,
correctness, or scientific merit. The matrix always shows all five papers;
filters apply to the map.

## Controls

Drag to rotate; scroll or pinch to zoom; Shift-drag or right-drag to pan.
Arrow keys rotate a focused canvas. Tab reaches the map nodes, and the numbered
rail provides a fixed entry for every manuscript. `/` opens search, `?` opens
help, `+` / `-` zoom, `0` resets, and Escape closes a dialog. Auto-rotation is
opt-in. The mobile reading panel follows the map; selecting a work scrolls to it.
Hashes such as `#3` and `#sparc` preserve a selection and support browser history.
