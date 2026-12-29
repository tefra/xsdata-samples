from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMeasureGroup:
    class Meta:
        name = "CT_MeasureGroup"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    caption: str = field(
        metadata={
            "type": "Attribute",
        }
    )
