from __future__ import annotations

from enum import StrEnum


class OpusShow(StrEnum):
    NEW = "new"
    REPLACE = "replace"
    EMBED = "embed"
    OTHER = "other"
    NONE = "none"
