from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:media:2009"


class ChapterType(StrEnum):
    IDENT = "IDENT"
    RECAP = "RECAP"
    INTRO = "INTRO"
    MAIN = "MAIN"
    CREDITS = "CREDITS"
