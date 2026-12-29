from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_scatter_style import StScatterStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtScatterStyle:
    class Meta:
        name = "CT_ScatterStyle"

    val: StScatterStyle = field(
        default=StScatterStyle.MARKER,
        metadata={
            "type": "Attribute",
        },
    )
