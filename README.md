# Maths 101: source code

Runnable examples for the book **Maths 101: From Arithmetic to Calculus with Python** by Amit Sharma. The book is being written, and code is added chapter by chapter. See [TOC.md](TOC.md) for the plan.

## Quick start

You need [uv](https://docs.astral.sh/uv/), which installs Python and the libraries for you. An ordinary laptop is fine.

```bash
git clone https://github.com/amitworx/maths-101.git
cd maths-101
uv sync
uv run chapters/ch01-first-calculations/03-four-operations/main.py
```

Run the tests and linter:

```bash
uv run pytest
uv run ruff check .
```

Each chapter has its own folder under [`chapters/`](chapters/), with one numbered folder for each topic and an `exercises/` folder with worked solutions.

## Licence

The code is released under the MIT License (see [LICENSE](LICENSE)). The text of the book is © Amit Sharma and isn't covered by this licence.
