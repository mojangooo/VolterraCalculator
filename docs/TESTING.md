# Testing — Volterra Calculator

This document describes **what is tested, how it is tested, and where the results can be found**.

## Overview

| Area | What is checked | How | Where to see results |
| --- | --- | --- | --- |
| Volterra algebra | Add, Subtract, Multiply (scalar) | Automated (pytest) | GitHub Actions, PR checks |
| Kernel symmetry | `make_symmetrical`, `is_symmetrical` | Automated (pytest) | GitHub Actions, PR checks |
| Output calculation (CPU) | First-order response `H1`, wraparound reordering of non-causal kernels | Automated (pytest) | GitHub Actions, PR checks |
| Storage | Writing and reading kernel CSV files, loading the bundled measured kernels | Automated (pytest) | GitHub Actions, PR checks |
| GPU operations | Concatenate (chain), Invert | Manual checklist | [`docs/test-protocols/`](test-protocols/) |
| GUI workflows | Create, Save, Load, Delete, Zero, plots, Cancel, start without GPU | Manual checklist | [`docs/test-protocols/`](test-protocols/) |

## Automated tests

The tests live in [`tests/`](../tests/) (files named `test_*.py`) and use [pytest](https://docs.pytest.org/). They are deterministic: inputs are small random kernels with fixed seeds, and every check is an assertion with an explicit expected value or tolerance.

| File | Checks |
| --- | --- |
| [`test_operations.py`](../tests/test_operations.py) | Adding two and three systems equals the element-wise sum of h0–h5; subtracting a system from itself gives zero; subtracting equals the element-wise difference; multiplying scales every kernel; no operation modifies its input systems. |
| [`test_symmetry.py`](../tests/test_symmetry.py) | `make_symmetrical` returns kernels that are symmetric under all index permutations (tolerance 1e-12); applying it twice changes nothing; for h2 it returns `(h2 + h2.T) / 2`; `is_symmetrical` detects an asymmetric h2. |
| [`test_response_cpu.py`](../tests/test_response_cpu.py) | The CPU first-order response equals NumPy's convolution `np.convolve(x, h1)`; the impulse response equals h1; `wraparoundToOrdered` moves the non-causal (negative) delays to the front of h1 and h2. |
| [`test_file_operations.py`](../tests/test_file_operations.py) | `writeKernels` creates the six files h0–h5; writing and reading back returns the same kernels, lengths and negative lengths (with and without non-causal part); loading the bundled measured kernels (`data/Volterra_Kernels/lmh3401_corr`) — currently an expected failure, see known issues. |

### Running the tests locally

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux: source .venv/bin/activate)
pip install -r requirements-test.txt
pytest
```

Expected result at the time of writing: `16 passed, 1 xfailed`.

### No GPU needed

The core modules create an OpenCL GPU context when they are imported. [`tests/conftest.py`](../tests/conftest.py) replaces `pyopencl` and `opencl_util` with stand-ins before importing them, so the tests run on any machine, including the GitHub runners. Only the NumPy code paths are tested automatically; GPU code is covered by the manual checklist.

## Where the tutor can see tests and test protocols

- **GitHub Actions:** every push and every pull request runs the workflow [`.github/workflows/tests.yml`](../.github/workflows/tests.yml) on Windows and Linux. The full log of each run is in the repository's **Actions** tab → workflow "Tests".
- **JUnit report:** each run uploads `test-report-windows-latest` and `test-report-ubuntu-latest` (JUnit XML) as artifacts on the run page.
- **Pull requests:** the "Tests" check is shown on every PR; a PR should only be merged when it is green (see [`CODE_REVIEW_CHECKLIST.md`](CODE_REVIEW_CHECKLIST.md)).
- **Manual protocols:** completed runs of the [manual checklist](MANUAL_TEST_CHECKLIST.md) are stored as dated files in [`docs/test-protocols/`](test-protocols/).

## Manual tests

The GPU operations and the GUI cannot run on the GitHub runners. They are tested with [`MANUAL_TEST_CHECKLIST.md`](MANUAL_TEST_CHECKLIST.md). For each run, copy the checklist into `docs/test-protocols/YYYY-MM-DD_<name>.md`, fill in the environment (OS, GPU, driver, commit SHA) and mark every item as **pass**, **fail** or **not tested**. Items that were not run are never marked as pass.

## Known issues found by the tests

| Issue | Evidence |
| --- | --- |
| The bundled measured kernels in `data/Volterra_Kernels/*/` use an older CSV format with one header line (length only); `readKernels` expects two (length and negative length) and fails with `IndexError`. | `test_bundled_measured_kernels_can_be_loaded` (expected failure, `strict=True`: it turns red once the bug is fixed, so the marker gets removed) |
| The code does not work with NumPy 2: CPU `H2`–`H5` use `np.math` (removed in NumPy 2.0), and `readKernels` calls `int()` on one-element arrays (an error in NumPy 2.5). The tests therefore run with `numpy<2`. | `requirements-test.txt`; filtered deprecation warning in `pytest.ini` |
| `is_symmetrical` compares exactly, so it reports kernels from `make_symmetrical` as asymmetric because of ~1e-16 rounding differences. | `test_make_symmetrical_result_is_symmetrical` uses a tolerance instead |
| Code review finding (not covered by an automated test yet): in the GPU chain kernel `volterraH4`, the first lower bound is `tau-l4` instead of `tau-l4+1`, which can read one element past `g_h4`. | `src/volterra_calc/core/Volterra_Operations_noncausal.py`, `volterraH4` |

## Adding tests

Add a `test_<topic>.py` file in `tests/`. Use the `small_system` fixture from `conftest.py` to create small random systems (`small_system(seed=1, length=3, nlen=0)`). Compare floating-point results with `np.testing.assert_allclose`. A bug fix should come with a test that fails before the fix and passes after it.
