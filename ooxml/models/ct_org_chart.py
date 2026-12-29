from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtOrgChart:
    class Meta:
        name = "CT_OrgChart"

    val: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
