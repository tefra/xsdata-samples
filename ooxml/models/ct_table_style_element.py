from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_table_style_type import StTableStyleType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableStyleElement:
    class Meta:
        name = "CT_TableStyleElement"

    type_value: StTableStyleType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    size: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
    dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "dxfId",
            "type": "Attribute",
        },
    )
