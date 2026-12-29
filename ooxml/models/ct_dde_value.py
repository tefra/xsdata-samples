from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_dde_value_type import StDdeValueType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDdeValue:
    class Meta:
        name = "CT_DdeValue"

    val: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    t: StDdeValueType = field(
        default=StDdeValueType.N,
        metadata={
            "type": "Attribute",
        },
    )
