# Code Review Checklist — Volterra Calculator

**Project:** TPSE — Volterra Calculator (TU Darmstadt)

**Purpose:** Make pull-request reviews consistent, useful, and traceable.

**Milestone:** Code Review Checklist — 2 December 2026

**Status:** Proposed team checklist — to be reviewed and agreed upon by the team.

## 1. Review workflow

1. **Author opens a Pull Request (PR)** with a short description, linked requirement/task (e.g., BAS-1, VIS-7), and instructions for testing.
2. **A team member other than the author reviews the PR.** Rotate reviewers across PRs so that every member participates in reviews over time.
3. **Reviewer checks the relevant items below**, inspects the changed code and, where practical, runs the affected functionality/tests.
4. **Reviewer leaves actionable feedback** directly on the relevant lines of code. Separate verified defects from questions and improvement suggestions.
5. **Author addresses feedback** or explains their reasoning; reviewer verifies fixes. After further changes, re-review affected code and repeat relevant checks against the final PR head commit.
6. **Record the review evidence** using the PR link, reviewer name, date, reviewed commit SHA, and review outcome. Resolve blocking findings before approval. Only merge according to the team's agreed process.

> A review comment is not the same as an approval. Choose **Comment** when raising questions or reporting unverified concerns; choose **Approve** only after sufficient review. Use **Request changes** when necessary changes are required before merging.

### Reviewer rotation

Keep an ordered list of active team members in a shared PR log or tracking sheet. Assign the next eligible reviewer for each new PR, skipping the author, unavailable members, and conflicts of interest. Record substitutions and reasons, then move the assigned reviewer to the end of the queue. Record the next reviewer so that assignments remain visible and workload can be checked over time. Add a reviewer familiar with the affected mathematics or GPU code when needed.

## 2. General code review checklist

Use this list as a guide. Mark **N/A** for items irrelevant to a particular PR. A reviewer does not need to copy every checkbox into GitHub; comments and a clear review outcome should make the review understandable.

Keep this master checklist unchecked. In the PR record, identify applicable sections or item text and distinguish **passed**, **failed**, **code-inspected only**, **not tested**, and **N/A** with evidence or reasons. Missing hardware means **not tested**, not a passing GPU check. For documentation-only changes, explain why application, GUI, and hardware checks are N/A.

### A. Requirements and correctness

- [ ] The PR explains **what changed and why**.
- [ ] Changes match the linked requirement/user story and its **acceptance criteria**.
- [ ] The code works for the normal use case and relevant edge cases.
- [ ] Existing features are preserved; no unintended regressions are apparent.
- [ ] Mathematical results are plausible and, where possible, checked against reference cases.

### B. Readability and maintainability

- [ ] Names of functions, classes, and variables are clear and consistent.
- [ ] Code is understandable without unnecessary duplication or complexity.
- [ ] Functions have reasonably focused responsibilities.
- [ ] Comments/docstrings explain non-obvious decisions rather than repeat the code.
- [ ] The change follows the project's existing structure (`core`, `gpu`, `gui`, `visualization`, `storage`).

### C. Error handling and robustness

- [ ] Expected failures are handled without an unnecessary application crash.
- [ ] User-facing errors are understandable and appropriate for the GUI.
- [ ] Missing files, invalid input, or unavailable resources are considered where relevant.
- [ ] Error handling does not silently hide important defects.
- [ ] Resources are released or cleaned up appropriately when an operation fails.

### D. Unit tests and regression verification

- [ ] Relevant deterministic, assertion-based unit tests have been added or updated; any coverage gap and alternative verification are explained.
- [ ] Existing related tests pass, or any failures are documented.
- [ ] The PR provides clear manual test steps when automated tests are insufficient.
- [ ] Tests cover relevant edge cases; a bug fix has a regression case that reproduces the defect before the fix and passes after it.
- [ ] Exact commands, input data, random seeds, expected/actual results, and numerical tolerances are recorded, including skipped or unverified checks.
- [ ] The reviewer clearly distinguishes **tested**, **code-inspected only**, and **not tested** behavior.

Current repository context: files in [`tests/`](../tests/) largely print or plot results and include legacy imports. A plot or benchmark alone does not establish an assertion-based regression suite or a passing test run. Record import failures explicitly and verify a test command before recommending it.

### E. Performance and numerical behavior

- [ ] Potentially expensive calculations do not introduce avoidable work or memory use.
- [ ] CPU/GPU data transfers and memory allocations are considered if relevant.
- [ ] Numerical precision, shapes/dimensions, and boundary cases are handled appropriately.
- [ ] Performance claims are supported by reproducible benchmarks (same input and comparable setup).
- [ ] Optimizations do not silently change the intended mathematical result.

### F. GUI and usability — PyQt5 (when relevant)

- [ ] The documented GUI entry point launches; affected operation buttons and their callbacks work with valid inputs.
- [ ] The application remains responsive during long-running operations, where applicable.
- [ ] Buttons, warnings, and tooltips reflect the actual available functionality.
- [ ] Invalid inputs lead to helpful feedback rather than unexpected behavior.
- [ ] Visualizations use understandable labels, units, and legends where relevant.
- [ ] Relevant workflows are checked after a GUI change (e.g., create, load, save, delete, visualize).
- [ ] Worker signals and widget updates respect Qt thread boundaries; progress indicators and controls recover after success, errors, or cancellation.
- [ ] Repeated operations, cancellation, and closing the window handle running workers safely and leave consistent application state and saved files.

### G. Documentation and project hygiene

- [ ] User/developer documentation is updated when behavior or setup changes.
- [ ] Dependencies, platform assumptions, and configuration changes are documented.
- [ ] No secrets, machine-specific paths, or unnecessary generated files were committed.
- [ ] The PR is reasonably scoped and its title/description are informative.
- [ ] Any AI-assisted contribution is recorded as required by the team's agreed documentation process.

## 3. Project-specific checks

Use only the relevant subsection for the change being reviewed.

### GPU / OpenCL operations

- [ ] Behavior is considered both **with** and **without** an available compatible OpenCL GPU.
- [ ] OpenCL context/queue/kernel creation failures are handled where applicable.
- [ ] Errors during a **running GPU operation** are considered, not just failures at startup.
- [ ] GPU-only operations are disabled or explained clearly when unavailable.
- [ ] Mathematical output agrees with available reference/previous results within an appropriate tolerance.
- [ ] GPU and CPU results are compared with analytical/reference cases using explicit absolute and relative tolerances, including zero-valued reference results.
- [ ] Device selection, buffer shapes/dtypes, index bounds, transfers, queue synchronization, and allocation limits are appropriate.
- [ ] Import/startup and execution are checked separately with a GPU, without a GPU but with a CPU OpenCL device, and without an OpenCL platform/runtime; untested scenarios are recorded.
- [ ] Any claimed fallback is verified through the application entry point. Distinguish a CPU OpenCL device from a Python/NumPy CPU path; if fallback is unsupported, verify the documented limitation and clear failure.
- [ ] Benchmarks specify hardware, input sizes, precision, and measurement method.

Current repository context: [`opencl_util.py`](../src/volterra_calc/gpu/opencl_util.py) attempts GPU-to-CPU OpenCL fallback in its standalone diagnostic, not in the reusable context factory. Both `Volterra_In_Out_6.py` and `Volterra_In_Out_7.py` initialize OpenCL at import. Setting `use_opencl=False` alone is not evidence that the application starts without a GPU.

### Volterra calculations and kernels

- [ ] Kernel orders `h0` to `h5`, dimensions, index order, symmetry, noncausal delays, and input/output shapes are validated.
- [ ] Operations such as add, subtract, multiply, chain, and invert preserve intended semantics.
- [ ] Changed calculations are checked with small analytical examples; oversampling and resampling preserve intended sampling conventions.
- [ ] Boundary values, empty/invalid data, and precision-sensitive cases are considered.
- [ ] CSV import/export preserves all six kernels and delay metadata; missing, malformed, or incomplete sets and partial writes are handled clearly.

### Interactive visualization

- [ ] Sliders and controls update the intended inputs/plots correctly.
- [ ] Visual changes do not unintentionally alter the underlying Volterra operator.
- [ ] Axes, legends, and units make the plots interpretable.
- [ ] UI remains usable for expected input sizes and relevant error conditions.

## 4. Example: BAS-1 — Start without GPU

For PRs implementing **BAS-1**, review against the requirement's acceptance criteria:

These are target checks for BAS-1, not a statement that the current application already supports them.

- [ ] **No compatible GPU/OpenCL device at startup:** the main GUI opens and shows an appropriate warning.
- [ ] **CPU-capable functions remain usable:** Create, Load, Save, Delete, Add, Subtract, and Multiply.
- [ ] **GPU-required operations:** Concatenate/Chain and Invert are disabled or unavailable as specified.
- [ ] **With an available GPU:** existing GPU functionality still works.
- [ ] **OpenCL installed but no device available:** startup remains safe and the warning is shown.
- [ ] **GPU fails during an operation:** the application displays an error dialog and remains running.
- [ ] The test report identifies which scenarios were actually tested and which remain unverified.

> Example review question: “The code checks GPU availability at startup. How are failures during an ongoing GPU operation handled? Can we verify that an error is displayed and the GUI stays open?”

## 5. Review record template

Add a short record to the PR description, a review comment, or the team's chosen project-tracking location. **Do not mark checks as passed without evidence.**

| Field | Entry |
| --- | --- |
| PR link | `https://github.com/mojangooo/VolterraCalculator/pull/…` |
| Requirement / task | `BAS-1`, `VIS-7`, etc. |
| TPSE milestone criterion | Criterion identifier and link in the team's milestone index |
| Reviewed revision | Full final PR head commit SHA; re-review after later changes |
| Checklist version | Commit permalink to the checklist used for this review |
| Author | Name |
| Reviewer | Name (different from author) |
| Rotation | Shared log/queue link, assigned reviewer, substitutions with reasons, next reviewer |
| Review date | YYYY-MM-DD |
| Review method | Code inspection / automated tests / manual tests |
| Applicable checks and status | Section/item; passed / failed / code-inspected only / not tested / N/A, with evidence or reason |
| Environment (if tested) | OS, Python/dependency versions, device, driver, OpenCL runtime/availability |
| Automated validation | Exact commands, inputs, seeds, expected/actual results, tolerances, logs and skipped checks |
| Manual GUI validation | Steps, input system, expected/actual results, screenshots where useful |
| GPU/fallback validation | Environment and import/startup/execution outcomes for each tested scenario; untested cases |
| Findings | Inline comment links, severity, and blocking or nonblocking status |
| Outcome | Comment / Approve / Request changes, reviewer, date, and reviewed SHA |
| Follow-up | Fix commit links, reviewer verification/retest results, and remaining issues with owners |

## 6. Evidence for the TPSE milestone

The team should be able to show the tutor (TB):

- **Where the checklist is stored:** this file in the team repository.
- **When code reviews happen:** e.g., after a PR is opened and before it is merged, following the team's agreed workflow.
- **How reviewers rotate:** different people review different PRs; keep reviewer names visible in GitHub or the team's tracking sheet.
- **Concrete examples:** links to real GitHub PR discussions and submitted reviews, including any follow-up changes.
- **How the process is maintained:** update this checklist if the team learns that an important review criterion is missing.

For each example, link the milestone criterion to the PR, reviewed commit, review comments, validation evidence, corrections, and final decision. Preserve logs and screenshots in a durable team location before temporary CI artifacts expire. Existing benchmark reports are evidence only when their generating command, environment, and reviewed revision are known. Map this record to the team's actual TPSE assessment criteria.

Keep failed or untested outcomes and their disposition visible. A checked box alone is insufficient evidence; approval of an earlier revision does not cover subsequent changes. Add the merge commit link when available so the reviewed change can be traced into the project history.

**Initial example to consider:** [PR #3 — BAS-1 Start ohne GPU](https://github.com/mojangooo/VolterraCalculator/pull/3). Verify that the review was submitted before using it as a completed example.

---
