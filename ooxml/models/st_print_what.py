from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StPrintWhat(StrEnum):
    SLIDES = "slides"
    HANDOUTS1 = "handouts1"
    HANDOUTS2 = "handouts2"
    HANDOUTS3 = "handouts3"
    HANDOUTS4 = "handouts4"
    HANDOUTS6 = "handouts6"
    HANDOUTS9 = "handouts9"
    NOTES = "notes"
    OUTLINE = "outline"
