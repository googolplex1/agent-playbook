---
name: python-coding
description: Use when writing, changing, debugging, or reviewing Python scripts and packages. Match the project's Python version and tools, then check the behavior its callers rely on.
---

# Write Python that runs where it is used

## Start with the project

Read the caller, a relevant test if one exists, and the project's instructions. Preserve the supported Python versions and the interface callers use, including exit codes and file formats. Local conventions take precedence; use the defaults below to fill gaps. Ask if a conflict remains unclear.

Run Python and its tools through the project's environment. Use the documented Hatch or uv commands rather than picking up `python` from `PATH`. If a Hatch project defines `hatch run fix`, use it and check what it changed. Run both a linter and a type checker.

- **New maintained project:** Use uv, add Ruff and mypy as development dependencies, and enable strict mypy in `pyproject.toml`. For example, if the package lives in `src/`, run `uv run ruff check src/` and `uv run mypy src/`.
- **Standalone utility:** Keep the requested file runnable on its own. For a standard-library script, use `uv run --no-project script.py`, `uvx ruff check script.py`, and `uvx mypy --strict script.py`. No project scaffold is needed.

## Choose code a colleague can read

Reuse what the project already has. If the caller works with pandas DataFrames, start with `pd.read_csv`. For a dependency-free script, consider Python's `csv` module. Write a parser only if the existing readers cannot handle a concrete requirement. Prefer a simple function when it does the job; use a class when it makes the behavior easier to follow.

Type the parameters and return value of every function and method, including private helpers and tests. Let the checker infer obvious locals. Use a dataclass with typed fields for a result made of distinct facts; use `dict[str, int]` for counts keyed by serial number. Avoid `dict[Any, Any]` as a substitute for describing the result. For an untyped vendor driver, wrap the calls you use, check or convert the values there, and expose concrete types. Keep any necessary type-checker exception specific to that boundary.

Give every public and private function and method a docstring. One sentence is enough for a simple helper. Use NumPy-style sections for useful details such as units, required DataFrame columns and their meanings, or failure conditions. If a comment has to explain what a block does, simplify the code. Keep brief comments that explain a non-obvious reason, such as why firmware needs a register bit set.

## Decide when to check inputs

Check early when a bad input would waste significant time or silently produce a wrong result. Before a long calculation, check that its required columns exist and that their contents meet the assumptions the calculation relies on. Report which input failed and what was expected.

If a plotting helper passes a DataFrame straight to a library that immediately raises on a missing column, document the columns and let the library raise. Skip a duplicate check unless it catches a different problem. For example, if missing readings would silently become zero, handle them explicitly: `0.0` can be a valid measurement.

## Verify without operating equipment

Exercise the failing input and a nearby working case through the interface people use. Unit-test helpers with ordinary data, captured responses, or a fake driver. Importing the module or collecting unit tests must not start a measurement. Check what a test command runs before using it on a bench project. Get explicit authorization before running anything that operates live equipment. Report what passed offline and which behavior still needs a bench run.
