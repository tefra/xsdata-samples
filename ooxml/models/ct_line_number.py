from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_line_number_restart import StLineNumberRestart

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtLineNumber:
    class Meta:
        name = "CT_LineNumber"

    count_by: int | None = field(
        default=None,
        metadata={
            "name": "countBy",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    start: int = field(
        default=1,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    distance: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    restart: StLineNumberRestart = field(
        default=StLineNumberRestart.NEW_PAGE,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
