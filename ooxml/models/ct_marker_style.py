from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_marker_style import StMarkerStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtMarkerStyle:
    class Meta:
        name = "CT_MarkerStyle"

    val: StMarkerStyle = field(
        metadata={
            "type": "Attribute",
        }
    )
