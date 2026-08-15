# Advanced Data Structures & Algorithms

Implementation from scratch of core data structures and algorithms, built for the Algorithms & Data Structures course at ICAI (Universidad Pontificia Comillas). Developed with a classmate as a paired course project.

## What's in here

- **`proyecto.py`** — the application entry point: builds both a `BinaryTree` and a `RedBlackTree` from a Spanish word list (RAE dictionary), either in alphabetical or randomized insertion order, and prints a comparison summary (height, balance, average depth, longest path) between the two structures.
- **`data_structures/`** — the underlying implementations, imported by `proyecto.py`:
  - **`RedBlackTree.py`** — a self-balancing binary search tree implemented from first principles: insertion and deletion with full rotation/fixup logic, in-order/pre-order/post-order/level-order traversals, height, balance checks, average leaf depth, longest root-to-leaf path, and a `matplotlib`/`networkx`-based visualizer.
  - **`BinaryTree.py`** — a standard (non-balancing) binary search tree with the same set of operations (insert, delete, traversals, height, balance analysis, visualization), used as a baseline to compare against the red-black tree.
  - **`Cola.py`** — a fixed-capacity circular queue (`Queue`), used internally for level-order traversal.

## Why this project

The core exercise was implementing red-black tree insertion and deletion correctly — including all rotation cases and fixup logic — from scratch, and then using it as the backing structure for something concrete (an in-memory dictionary lookup built from a real Spanish word list) to compare its balance properties against a plain, unbalanced binary search tree.

## Running it

```bash
pip install networkx matplotlib
python proyecto.py
```

`proyecto.py` expects a text file `palabras_RAE_cleaned_noaccents.txt` in the same directory, with one word per line (a cleaned, accent-stripped Spanish word list). It is not included in this repository due to its size (~550k lines) — any similarly formatted word list works.

`RedBlackTree.py` and `BinaryTree.py` also each have their own interactive test menu (no external data needed) — run them as modules from the repo root, not as standalone scripts, since they use relative imports:

```bash
python -m data_structures.BinaryTree
python -m data_structures.RedBlackTree
```

## Author

Alejandro Corredera Bote — paired project for the Algorithms & Data Structures course, 1st year, Ingeniería Matemática e IA (ICAI).
