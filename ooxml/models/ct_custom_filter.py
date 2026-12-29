from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_filter_operator import StFilterOperator

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomFilter:
    class Meta:
        name = "CT_CustomFilter"

    operator: StFilterOperator = field(
        default=StFilterOperator.EQUAL,
        metadata={
            "type": "Attribute",
        },
    )
    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
