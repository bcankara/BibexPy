"""CITATION.cff must name the version that is being released.

GitHub's "Cite this repository" button reads CITATION.cff at the repository root.
Its ``version`` has to follow ``python_pkg/pyproject.toml`` on every release, and
``date-released`` has to change with it; this test fails the CI run when the
version was bumped in one file but not the other.
"""

import re
from pathlib import Path

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[3]
_CFF = _REPO_ROOT / "CITATION.cff"
_PYPROJECT = _REPO_ROOT / "python_pkg" / "pyproject.toml"


def _field(text: str, pattern: str) -> str:
    m = re.search(pattern, text, re.MULTILINE)
    assert m, f"pattern not found: {pattern}"
    return m.group(1)


@pytest.mark.skipif(not (_CFF.exists() and _PYPROJECT.exists()),
                    reason="repository checkout not available")
def test_citation_version_matches_package_version():
    cff = _CFF.read_text(encoding="utf-8")
    pyproject = _PYPROJECT.read_text(encoding="utf-8")
    package_version = _field(pyproject, r'^version\s*=\s*"([^"]+)"')
    cff_version = _field(cff, r'^version:\s*"?([^"\s]+)"?')
    assert cff_version == package_version, (
        f"CITATION.cff version {cff_version} != pyproject version {package_version}; "
        "update version and date-released in CITATION.cff when releasing"
    )
    assert re.search(r'^date-released:\s*"?\d{4}-\d{2}-\d{2}"?', cff, re.MULTILINE)
