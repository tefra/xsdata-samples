from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_cell_type import StCellType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalCell:
    class Meta:
        name = "CT_ExternalCell"

    v: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    r: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    t: StCellType = field(
        default=StCellType.N,
        metadata={
            "type": "Attribute",
        },
    )
    vm: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
