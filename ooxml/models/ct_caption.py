from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_caption_pos import StCaptionPos
from ooxml.models.st_chapter_sep import StChapterSep
from ooxml.models.st_number_format import StNumberFormat
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtCaption:
    class Meta:
        name = "CT_Caption"

    name: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    pos: StCaptionPos | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    chap_num: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "chapNum",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    heading: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_label: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "noLabel",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_fmt: StNumberFormat | None = field(
        default=None,
        metadata={
            "name": "numFmt",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    sep: StChapterSep | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
