from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_conditional_format import CtConditionalFormat

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtConditionalFormats:
    class Meta:
        name = "CT_ConditionalFormats"

    conditional_format: list[CtConditionalFormat] = field(
        default_factory=list,
        metadata={
            "name": "conditionalFormat",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
