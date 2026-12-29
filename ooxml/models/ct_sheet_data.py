from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_row_2 import CtRow2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheetData:
    class Meta:
        name = "CT_SheetData"

    row: list[CtRow2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
