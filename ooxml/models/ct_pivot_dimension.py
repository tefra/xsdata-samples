from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotDimension:
    class Meta:
        name = "CT_PivotDimension"

    measure: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    unique_name: str = field(
        metadata={
            "name": "uniqueName",
            "type": "Attribute",
        }
    )
    caption: str = field(
        metadata={
            "type": "Attribute",
        }
    )
