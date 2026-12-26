from __future__ import annotations

from enum import StrEnum


class AccidentalSize(StrEnum):
    FULL = "full"
    CUE = "cue"
    GRACE_CUE = "grace-cue"
    LARGE = "large"
