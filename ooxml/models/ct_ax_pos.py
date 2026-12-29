from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ax_pos import StAxPos

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtAxPos:
    class Meta:
        name = "CT_AxPos"

    val: StAxPos = field(
        metadata={
            "type": "Attribute",
        }
    )
