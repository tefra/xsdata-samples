from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


class StScript(StrEnum):
    ROMAN = "roman"
    SCRIPT = "script"
    FRAKTUR = "fraktur"
    DOUBLE_STRUCK = "double-struck"
    SANS_SERIF = "sans-serif"
    MONOSPACE = "monospace"
