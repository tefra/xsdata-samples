from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StCredMethod(StrEnum):
    INTEGRATED = "integrated"
    NONE = "none"
    STORED = "stored"
    PROMPT = "prompt"
