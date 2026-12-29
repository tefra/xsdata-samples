from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_part import CtTablePart

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableParts:
    class Meta:
        name = "CT_TableParts"

    table_part: list[CtTablePart] = field(
        default_factory=list,
        metadata={
            "name": "tablePart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
