from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_underline_values import StUnderlineValues

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtUnderlineProperty:
    class Meta:
        name = "CT_UnderlineProperty"

    val: StUnderlineValues = field(
        default=StUnderlineValues.SINGLE,
        metadata={
            "type": "Attribute",
        },
    )
