from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_control_3 import CtControl3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtControls:
    class Meta:
        name = "CT_Controls"

    control: list[CtControl3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
