from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_chapter_sep import StChapterSep
from ooxml.models.st_number_format import StNumberFormat

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPageNumber:
    class Meta:
        name = "CT_PageNumber"

    fmt: StNumberFormat = field(
        default=StNumberFormat.DECIMAL,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    start: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    chap_style: int | None = field(
        default=None,
        metadata={
            "name": "chapStyle",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    chap_sep: StChapterSep = field(
        default=StChapterSep.HYPHEN,
        metadata={
            "name": "chapSep",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
