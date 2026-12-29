from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheetCalcPr:
    class Meta:
        name = "CT_SheetCalcPr"

    full_calc_on_load: bool = field(
        default=False,
        metadata={
            "name": "fullCalcOnLoad",
            "type": "Attribute",
        },
    )
