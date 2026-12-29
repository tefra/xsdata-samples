from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtColorFilter:
    class Meta:
        name = "CT_ColorFilter"

    dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "dxfId",
            "type": "Attribute",
        },
    )
    cell_color: bool = field(
        default=True,
        metadata={
            "name": "cellColor",
            "type": "Attribute",
        },
    )
