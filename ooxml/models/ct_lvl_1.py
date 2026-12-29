from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_str_val import CtStrVal

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLvl1:
    class Meta:
        name = "CT_Lvl"

    pt: list[CtStrVal] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
