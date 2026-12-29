from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StFtnPos(StrEnum):
    PAGE_BOTTOM = "pageBottom"
    BENEATH_TEXT = "beneathText"
    SECT_END = "sectEnd"
    DOC_END = "docEnd"
