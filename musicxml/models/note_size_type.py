from __future__ import annotations

from enum import StrEnum


class NoteSizeType(StrEnum):
    CUE = "cue"
    GRACE = "grace"
    GRACE_CUE = "grace-cue"
    LARGE = "large"
