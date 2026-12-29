from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_radar_style import StRadarStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtRadarStyle:
    class Meta:
        name = "CT_RadarStyle"

    val: StRadarStyle = field(
        default=StRadarStyle.STANDARD,
        metadata={
            "type": "Attribute",
        },
    )
