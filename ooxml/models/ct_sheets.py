from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_sheet import CtSheet

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheets:
    class Meta:
        name = "CT_Sheets"

    sheet: list[CtSheet] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
