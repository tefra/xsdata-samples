from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_size_represents import StSizeRepresents

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtSizeRepresents:
    class Meta:
        name = "CT_SizeRepresents"

    val: StSizeRepresents = field(
        default=StSizeRepresents.AREA,
        metadata={
            "type": "Attribute",
        },
    )
