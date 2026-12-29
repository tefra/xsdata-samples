from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_format import CtFormat

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFormats:
    class Meta:
        name = "CT_Formats"

    format: list[CtFormat] = field(
        default_factory=list,
        metadata={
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
