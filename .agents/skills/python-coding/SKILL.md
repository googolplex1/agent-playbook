---
name: python-coding
description: Use when writing, changing, debugging, or reviewing Python scripts and packages. Match the project's Python version and tools, then check the behavior its callers rely on.
---

# Write Python that runs where it is used

## Start with the project

Read the caller, a relevant test if one exists, and the project's instructions. Check `requires-python`, CI, and deployment notes for the versions the code must support. Preserve the interface callers use, including exit codes and file formats. Local conventions take precedence; use the defaults below to fill gaps. For example, fix a bug in a Python 3.10 project using its existing `unittest` suite without introducing a newer Python feature or migrating tests to `pytest`. Ask if the right choice is still unclear.

Run Python and its tools through the project's environment. Use the documented Hatch or uv commands rather than picking up `python` from `PATH`. If a Hatch project defines `hatch run fix`, use it and check what it changed. Run both a linter and a type checker: a clean Ruff run does not mean the types are correct. If a maintained project has no linter, the one to set up is Ruff, using the project's existing environment manager. Where no type checker is established, the one to set up is strict mypy; keep Pyright or another checker where the project already uses it.

Setting up a checker is a change of its own. Do it when the task is to set up the project or the user agrees, not inside an unrelated fix. Until then, `uvx ruff check path/to/file.py` lints a file without touching the project. If nothing could check the types, say so. Fix what the checkers find in the code you changed. Report findings that were already there instead of fixing them as part of the task.

- **New maintained project:** Use uv, add Ruff and mypy as development dependencies, and enable strict mypy in `pyproject.toml`. For example, if the package lives in `src/` and its tests in `tests/`, run `uv run ruff check src/ tests/` and `uv run mypy src/ tests/`.
- **Standalone utility:** Keep the requested file runnable on its own. For a standard-library script, use `uv run --no-project script.py`, `uvx ruff check script.py`, and `uvx mypy --strict script.py`. If the script imports third-party packages, `uv run --no-project --with pandas script.py` supplies them for one run. To make the file carry its own requirements, use `uv add --script script.py pandas`, check the `requires-python` line it writes, and run `uv run script.py`. Give mypy the same packages or their stubs, as in `uvx --with pandas-stubs mypy --strict script.py`. No project scaffold is needed.

## Choose code a colleague can read

Start by asking whether the code needs to exist at all. If pandas is part of the project and a DataFrame fits the caller, use `pd.read_csv`. For a dependency-free script, consider Python's `csv` module. Before writing a custom parser, name the input the existing readers cannot handle. Quoted commas, for example, are already handled by CSV readers; a one-line regex makes that case harder to get right.

Once custom code is justified, choose the simplest form a colleague can follow. A single function wins over a reader/transformer/writer class hierarchy when it does the same job. A class is useful when it keeps related state and behavior together. Fewer lines alone do not make either design better.

## Make the types and docstrings useful

Type the parameters and return value of every function and method, including private helpers and tests. Let the checker infer `count = len(samples)`; annotate a local when the type would otherwise be unclear, as in `failures: list[FailedRun] = []`.

If a result has a device ID, a temperature, and a pass/fail flag, give it a dataclass with typed fields such as `device_id: str`, `temperature_c: float`, and `passed: bool`. Returning `dict[Any, Any]` would make every caller guess the keys and types. Counts keyed by serial numbers are a genuine mapping: `dict[str, int]` describes them well. For an untyped vendor driver, wrap the calls you use, check or convert the values there, and expose concrete types. Keep any necessary type-checker exception specific to that boundary.

Give every function and method a docstring, whether it is public, private, or a test. One sentence is enough for a simple helper or test. Use NumPy-style `Parameters`, `Returns`, or `Raises` sections where they help. For a `pd.DataFrame` parameter, name the columns and say what their contents mean: “Each row is one reading. `elapsed_s` is time since the run started; `voltage_v` is the measured voltage.” Skip sections that would only repeat the signature. Ruff's default rules and mypy do not check for docstrings, so look for missing ones in your diff.

If a comment has to explain what a block does, simplify the code. Keep brief comments that explain a non-obvious reason, such as why firmware needs a register bit set before the first reading.

## Decide when to check inputs

Check early when a bad input would waste significant time or silently produce a wrong result. For example, read the required header from an input file before starting an hour-long calculation. Check the columns and contents the calculation depends on, and report which input failed and what was expected.

If a plotting helper passes a DataFrame straight to a library that immediately raises on a missing column, document the columns and let the library raise. Five helpers using the same frame do not need five schema checks. Do check for mistakes the library would accept silently, such as a missing reading being treated as zero: `0.0` can be a valid measurement.

## Verify without operating equipment

Exercise the failing input and a nearby working case through the interface people use. For a standalone script, run the command on sample data and check its output and exit code. Unit-test helpers with ordinary data, captured responses, or a fake driver. A parser fix can be verified against a captured response; the same test cannot verify instrument timing. Report exactly what passed offline and what remains untested.

Keep actual measurements out of the unit suite, including test collection and module imports. Leave instrument-specific setup and retry decisions with the project that knows the equipment. Check what a bench project's test command runs, and get explicit authorization before operating live equipment.
