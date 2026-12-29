from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_crosses import StCrosses

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtCrosses:
    class Meta:
        name = "CT_Crosses"

    val: StCrosses = field(
        metadata={
            "type": "Attribute",
        }
    )
