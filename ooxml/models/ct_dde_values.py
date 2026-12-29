from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dde_value import CtDdeValue

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDdeValues:
    class Meta:
        name = "CT_DdeValues"

    value: list[CtDdeValue] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    rows: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
    cols: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
