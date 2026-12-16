# Manual Test Checklist — Volterra Calculator

Covers what the automated tests cannot: the GUI and the GPU operations.

**How to use:** copy this file to `docs/test-protocols/YYYY-MM-DD_<name>.md`, fill in the header, run the steps in order and set each result to **pass**, **fail** or **not tested**. Add a note for every fail (what happened, screenshot or error text). Never mark an item as pass without running it.

Start the app with `python src/volterra_calc/gui/GUI_pyInput.py`.

## Header

| Field | Entry |
| --- | --- |
| Tester | |
| Date | |
| Commit SHA (`git rev-parse HEAD`) | |
| OS | |
| Python / NumPy version | |
| GPU and driver (or "none") | |
| OpenCL platform (`python src/volterra_calc/gpu/opencl_util.py`) | |

## Checklist

| # | Step | Expected result | Result | Note |
| --- | --- | --- | --- | --- |
| 1 | Start the app on a machine **with** an OpenCL GPU | Main window opens, no error | | |
| 2 | Start the app on a machine **without** an OpenCL GPU | Main window opens or a clear message is shown (no silent crash) | | |
| 3 | Create: name `A`, kernel input `h1[0] = 1` and `h2[0, 0] = 0.5`, click **Create System** | Success message; `A` appears in the list and both dropdowns; files `h0A.csv`–`h5A.csv` exist in `data/Volterra_Kernels/` | | |
| 4 | Create with an empty name, then with empty kernel input | Error message, nothing created | | |
| 5 | Create with invalid input, e.g. `h1[0] = ` | Error message, app keeps running | | |
| 6 | Save: click **Save System**, enter `A` | Success message | | |
| 7 | Load: restart the app, click **Load System**, enter `A` | `A` appears in the list | | |
| 8 | Load a name that does not exist | Warning that the system could not be found | | |
| 9 | Create a second system `B` (`h1[0] = 2`) | `B` appears in the list | | |
| 10 | Add: select `A` and `B`, output name `C`, click **Add** | Success message; `C` appears; Plot Kernels of `C` shows h1 = 3 at τ1 = 0 | | |
| 11 | Subtract: `B` − `A`, output `D` | `D` appears; h1 = 1 at τ1 = 0 | | |
| 12 | Multiply: select `A`, factor `2`, output `E` | `E` appears; h1 = 2 at τ1 = 0 | | |
| 13 | Binary operation with second system "None" | Error "This operation requires two systems" | | |
| 14 | Concatenate (GPU): `A` then `B`, output `F` (can take minutes with the default kernel sizes) | Progress bar, then success; `F` appears; h1 = 2 at τ1 = 0 (1 · 2) | | |
| 15 | Invert (GPU): select `A`, output `G` (slower than Concatenate) | Progress bar, then success; `G` appears | | |
| 16 | Cancel: start Invert on `A`, click **Cancel Operation** | Progress bar disappears, "cancelled" message, app keeps running | | |
| 17 | Plot Overview: select `A` | Window with step response, frequency response, h1, h2, h3 | | |
| 18 | Plot Kernels: select `A` | Plots of h1–h3; h4 and h5 windows with working τ4/τ5 sliders | | |
| 19 | Zero Kernels: select `E` | Success message; Plot Kernels of `E` shows all kernels at zero | | |
| 20 | Delete: select `E`, click **Delete System** | `E` disappears from list and dropdowns; its six CSV files are deleted | | |

## Summary

| Passed | Failed | Not tested |
| --- | --- | --- |
| | | |
