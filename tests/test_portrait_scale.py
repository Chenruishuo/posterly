"""Static guard: ``portrait_2col_neutral.html`` defines a portrait-calibrated
``--fs-1..9`` font scale instead of copying the 60in landscape scale verbatim.

On a 24in x 36in (610 x 914 mm) portrait board, inheriting landscape's 12u
(34pt) body and 32u (91pt) title wraps headlines into 4-5 lines and overflows
real paper content immediately.
"""
from __future__ import annotations

import re
from pathlib import Path

_TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "templates"
_FS_RE = re.compile(r"--fs-(\d)\s*:\s*calc\(\s*([0-9]+(?:\.[0-9]+)?)\s*\*\s*var\(--u\)\s*\)")


def _extract_fs_scale(name: str) -> dict[int, float]:
    css = (_TEMPLATE_DIR / name).read_text(encoding="utf-8")
    return {int(k): float(v) for k, v in _FS_RE.findall(css)}


def test_portrait_font_scale_calibrated_below_landscape() -> None:
    portrait = _extract_fs_scale("portrait_2col_neutral.html")
    landscape = _extract_fs_scale("landscape_4col_neutral.html")

    assert set(portrait) == set(range(1, 10)), f"expected --fs-1..9, got {sorted(portrait)}"
    for step in range(1, 9):
        assert portrait[step] < portrait[step + 1], (
            f"portrait --fs-{step} ({portrait[step]}u) must be < --fs-{step + 1} ({portrait[step + 1]}u)"
        )
    # Portrait 24in canvas must use a meaningfully smaller print scale than 60in landscape
    assert portrait[4] <= 9.0 and portrait[4] < landscape[4], (
        f"portrait body --fs-4 ({portrait[4]}u) should be calibrated for 24in width (<=9u), not landscape ({landscape[4]}u)"
    )
    assert portrait[9] <= 24.0 and portrait[9] < landscape[9], (
        f"portrait title --fs-9 ({portrait[9]}u) should be calibrated for 24in width (<=24u), not landscape ({landscape[9]}u)"
    )
