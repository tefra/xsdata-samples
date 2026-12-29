from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_layout_target import StLayoutTarget

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLayoutTarget:
    class Meta:
        name = "CT_LayoutTarget"

    val: StLayoutTarget = field(
        default=StLayoutTarget.OUTER,
        metadata={
            "type": "Attribute",
        },
    )
