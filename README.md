<p align="center">
  <a href="https://bibexpy.com">
    <img src="apps/web/public/images/bibexpy-logo-full.png" alt="BibexPy — v2 Helium — Bibliometrics Experience with Python" width="420">
  </a>
</p>

<p align="center">
  <strong>Merge and deduplicate Web of Science and Scopus exports, then prepare them for VOSviewer, Biblioshiny and CiteSpace — free, open source, runs locally.</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/bibexpy/"><img src="https://img.shields.io/pypi/v/bibexpy?color=0c2847&label=PyPI" alt="PyPI"></a>
  <a href="https://pypi.org/project/bibexpy/"><img src="https://img.shields.io/pypi/pyversions/bibexpy?color=0c2847" alt="Python"></a>
  <a href="https://www.gnu.org/licenses/gpl-3.0"><img src="https://img.shields.io/badge/License-GPL--3.0-4f1964.svg" alt="License: GPL-3.0"></a>
  <a href="https://doi.org/10.1016/j.softx.2025.102098"><img src="https://img.shields.io/badge/DOI-10.1016%2Fj.softx.2025.102098-0f766e" alt="DOI"></a>
</p>

<p align="center">
  🌐 <a href="https://bibexpy.com">bibexpy.com</a> ·
  📚 <a href="https://bibexpy.com/doc">Documentation</a> ·
  📄 <a href="https://doi.org/10.1016/j.softx.2025.102098">Paper (SoftwareX)</a> ·
  🧭 <a href="https://bibexpy.com/doc/guides/merge-wos-scopus-vosviewer/">Guide: merge WoS + Scopus for VOSviewer</a> ·
  ▶️ <a href="https://www.youtube.com/@BibexPy">YouTube</a>
</p>

---

> [!IMPORTANT]
> **Update to 2.2.5 if you merged data with pandas 3 installed.** Versions before 2.2.5 silently
> dropped records that have no DOI when running on pandas 3 (the default install since January 2026):
> within each source all DOI-less records collapsed into a single one. Check your environment with
> `python -c "import pandas; print(pandas.__version__)"`; if it reports 3.x, run
> `pip install -U bibexpy` and merge again. Results produced on pandas 2 are unaffected.

---

**BibexPy v2 (“Helium”)** — the successor to v1 (“Hydrogen”) — turns the original
command-line BibexPy into a **local web platform**, shipped as a single pip-installable
package. It merges, filters, harmonizes, enriches and exports Web of Science + Scopus
records with full provenance, and **never sends your licensed exports off your machine**.

<p align="center">
  <img src=".github/assets/bibexpy-home.png" alt="BibexPy v2 home screen" width="780">
</p>

### Two ways to use BibexPy

| | What it is | Best for |
|---|---|---|
| **Full app** (this repo) | `pip install bibexpy` → a local web platform: merge → filter → harmonize → enrich → export → report. | The complete, reproducible workflow on your own machine. |
| **BibexPy-Lite** | A lightweight notebook/terminal tool that runs the **same Smart Merge algorithm** — no web UI, no enrichment. | A quick WoS + Scopus **merge** in Google Colab or a terminal. |

Both share one merge algorithm, so results are identical.

<p align="center">
  <a href="https://github.com/bcankara/BibexPy-Lite">
    <img src=".github/assets/bibexpy-lite-logo.png" alt="BibexPy-Lite" width="420">
  </a>
  <br>
  <a href="https://github.com/bcankara/BibexPy-Lite"><b>BibexPy-Lite repo</b></a> ·
  <a href="https://colab.research.google.com/github/bcankara/BibexPy-Lite/blob/main/BibexPy_Lite.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
</p>

## Install

```bash
pip install bibexpy    # macOS / Linux: pip3 install bibexpy
python -m bibexpy      # macOS / Linux: python3 -m bibexpy   (browser opens automatically)
```

> **macOS / Linux:** on most systems the commands are **`python3` / `pip3`** — plain
> `python`/`pip` may not exist (or may point to an old Python 2). If `pip3` itself is
> missing, install it first: `python3 -m ensurepip --upgrade`
> (Debian/Ubuntu: `sudo apt install python3-pip`). On Windows it is usually
> `python` / `pip`.

**`python -m bibexpy` is the recommended way to start the app** — it works on every setup
out of the box, with no PATH configuration. The short `bibexpy` command works too once your
Python `Scripts` folder is on PATH — see
[Add `bibexpy` to PATH (Windows)](#add-bibexpy-to-path-windows) below.

Requires only **Python 3.10+** — no Node.js/npm needed (the Next.js UI ships precompiled
inside the wheel). Works on Windows, macOS and Linux.

```bash
python -m bibexpy --port 8080        # custom port
python -m bibexpy --no-browser       # server only
python -m bibexpy --storage ./data   # custom storage folder
python -m bibexpy --version          # → BibexPy 2.0.x (Helium)
```

(The short `bibexpy` command accepts exactly the same options.)

Projects/data live under `~/.bibexpy/storage`; settings and API keys under `~/.bibexpy/.env`
(managed from the in-app Settings page).

### Add `bibexpy` to PATH (Windows)

pip installs a `bibexpy.exe` launcher into your Python `Scripts` folder. With **Microsoft
Store Python** or `pip install --user`, that folder is usually **not** on PATH, so PowerShell
replies `bibexpy : The term 'bibexpy' is not recognized…`. Nothing is broken —
`python -m bibexpy` always works. To enable the short command as well:

- **Easiest** — start the app once with `python -m bibexpy`: it detects the situation and
  **offers to add itself to PATH** — answer <kbd>Y</kbd>, open a new terminal, done. (In
  non-interactive shells it prints a personalized copy-paste command instead; you can also
  force it with `python -m bibexpy --add-path`.)
- **Manual** — paste this into PowerShell, then open a **new** terminal:

  ```powershell
  $s = python -c "import sysconfig, os; c=[sysconfig.get_path('scripts','nt_user'), sysconfig.get_path('scripts')]; print(next((p for p in c if 'WindowsApps' not in p and os.path.exists(os.path.join(p,'bibexpy.exe'))), c[0]))"
  [Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path","User") + ";$s", "User")
  ```

- **Or use [pipx](https://pipx.pypa.io)** — `pipx install bibexpy` manages PATH for you.

On macOS/Linux the `bibexpy` command is normally on PATH right after `pip install`.

## Python and pandas support

BibexPy 2.4.x installs on Python 3.10 to 3.15 and works with both pandas 2.2+ and pandas 3.
CI checks that every dependency installs from ready-made wheels on Windows, macOS and Linux
for each of those Python versions, and runs the test suite (Python 3.12) on pandas 2 and on
pandas 3. On the bundled sample, every output (merged dataset, exports, logs) is identical
under the two pandas versions.

pandas 2 is no longer developed (the last release, 2.3.3, came out in September 2025) and
it has no installers for Python 3.15 and later. This is a transition period: 2.4.x keeps
supporting pandas 2 for now, but BibexPy 2.5 will require pandas 3 and therefore Python
3.11 or newer. If you are on Python 3.10, you can keep using 2.4.x.

## What's new in v2

- **Built-in sample dataset** — the first launch creates a ready-to-explore **Simple
  Project** (real Web of Science + Scopus exports), so you can try the whole pipeline
  before uploading your own data.
- **One-click Smart Merge** — staged record linkage with a **DOI-determinative** rule
  (records whose normalized DOIs differ are never merged; the one exception is a DOI that two
  indexers wrote with different separators, such as `jogh.12-05057` vs `JOGH.12.05057` — that
  only lifts the veto: the DOI is not counted as evidence, so the pair must still match on
  PMID, on title + year + first author, or on journal + volume + pages), identifier matching,
  and Jaro–Winkler title similarity with confidence scoring, plus field-level merging. Pairs
  it cannot resolve with certainty are kept separate and offered for an optional review
  right in the merge step. The result includes a copy-ready methodology paragraph.
- **ORCID-first author disambiguation** — ORCID identifiers as deterministic evidence, with a
  constrained field-similarity fallback only when coverage is incomplete.
- **Address harmonization** — organization roll-up to a canonical parent institution +
  country standardization.
- **Multi-source enrichment** — fetch-once-fill-all across CrossRef, OpenAlex, Scopus,
  DataCite, Unpaywall, Europe PMC and Semantic Scholar; identity fields (ORCID/ROR).
  Verifiable sources only — no ML-inferred metadata.
- **Precision-first reverse-DOI recovery** — a missing DOI is written only when title, year,
  authors and journal/ISSN agree. Preprint, peer-review-report, supplementary-file and
  repository (Zenodo, figshare…) DOIs are never written as the paper's DOI; a DOI already held
  by another record is not reused; ties are left blank. Every decision, including the DOIs that
  were not written and why, is saved to a downloadable log. OpenAlex is used only as a fallback;
  an optional free OpenAlex API key (Settings) lifts its shared keyless daily limit.
- **Reproducible filtering** — multi-facet inclusion/exclusion criteria, saved as reusable
  presets.
- **Quality dashboard** — a bibliometrically weighted health score + an exportable General
  Overview table (CSV / XLSX / PNG).
- **Provenance** — append-only audit log, pre-operation snapshots, isolated analyses, and an
  auto-generated methodology narrative for your paper's data-preparation section.
- **Structured export** — WoS plain text, VOSviewer TSV, BibTeX, RIS, CSV, TSV, XLSX
  (interoperable with VOSviewer & Biblioshiny).
- **Stable record IDs** — every record gets a sequential ID (1, 2, 3 …) when its analysis is
  created, like a database key. Edits, deletions, author splits, borderline decisions and
  snapshot restores always refer to that ID, never to a row position, so an operation cannot
  land on a different paper after rows were deleted or filtered. An ID is never reused; the
  source identifiers (UT, EID, DOI) stay in the data. Analyses saved by earlier versions are
  converted once, automatically, the first time the new version starts.
- **Long jobs keep running** — merges, enrichment and disambiguation run on the local server;
  you can leave the page or reload it and the progress is still shown on every page of the
  project. Uploads and merges lock the screen until they finish; while a background job
  (enrichment, disambiguation) runs, the controls that change the data are disabled, and the
  server refuses any edit that would collide with the job.
- **English and Turkish** — the whole interface, the downloadable operation logs and the PDF
  diagrams follow the language you choose; generated data files (Excel/CSV outputs) use
  English column names and values.

## Workflow

A guided five-step pipeline:

**Data & Merge → Records & Filtering → Harmonization → Export → Report**

Raw Scopus (`.csv`) and Web of Science (`.txt`) exports are uploaded and merged in a single
click (file preparation runs implicitly), and each merge is stored as an isolated,
reproducible analysis.

## Repository layout

```
apps/
  web/              # Next.js 14 frontend (static-exported into the wheel)
  api/              # FastAPI backend (documented HTTP API under /api)
packages/
  bibex_core/       # core bibliometric library (converters, merge, C1 utils, …)
python_pkg/         # PyPI packaging — builds the single pip wheel
scripts/            # build_wheel.sh / build_wheel.ps1
.github/workflows/  # release.yml — tag → wheel → PyPI (Trusted Publishing)
```

The published wheel bundles the **prebuilt** frontend (`_web`) + backend (`_server`) +
vendored core, so end users need no Node.js. Those build-time copies are git-ignored — the
source of truth is `apps/` and `packages/`, and the wheel is regenerated by CI.

## Development

```bash
# Backend (port 8001)
cd apps/api
pip install -r requirements.txt
pip install -e ../../packages/bibex_core
uvicorn main:app --reload --port 8001

# Frontend (port 3000) — separate terminal
cd apps/web
npm install
npm run dev
```

Then open <http://localhost:3000>. Run tests with `cd apps/api && python -m pytest -q`.

## Build the wheel (maintainers)

```bash
bash scripts/build_wheel.sh      # macOS / Linux
pwsh scripts/build_wheel.ps1     # Windows
```

→ `python_pkg/dist/bibexpy-<version>-py3-none-any.whl` — a pure-python `py3-none-any` wheel
that installs on Windows / macOS / Linux with no compiler.

## Release

Tagging a version triggers GitHub Actions, which builds the wheel (with Node) and publishes
it to PyPI via **Trusted Publishing (OIDC)** — no API tokens stored:

```bash
git tag v2.0.0 && git push origin v2.0.0
```

## Links

[Website](https://bibexpy.com) ·
[Docs](https://bibexpy.com/doc) ·
[YouTube](https://www.youtube.com/@BibexPy) ·
[X / Twitter](https://twitter.com/BibexPy) ·
[Instagram](https://www.instagram.com/bibexpy/) ·
[Paper (SoftwareX)](https://doi.org/10.1016/j.softx.2025.102098)

## License

[GPL-3.0-or-later](https://www.gnu.org/licenses/gpl-3.0).

## Citation

If you use BibexPy in your research, please cite:

> Kara, B. C., Şahin, A., & Dirsehan, T. (2025). BibexPy: Harmonizing the bibliometric
> symphony of Scopus and Web of Science. *SoftwareX*, 30, 102098.
> <https://doi.org/10.1016/j.softx.2025.102098>

```bibtex
@article{bibexpy2025,
  title   = {BibexPy: Harmonizing the bibliometric symphony of {Scopus} and {Web of Science}},
  author  = {Kara, Burak Can and {\c{S}}ahin, Alperen and Dirsehan, Ta{\c{s}}k{\i}n},
  journal = {SoftwareX},
  volume  = {30},
  pages   = {102098},
  year    = {2025},
  doi     = {10.1016/j.softx.2025.102098}
}
```
