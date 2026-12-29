from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_3 import CtColor3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMrucolors:
    class Meta:
        name = "CT_MRUColors"

    color: list[CtColor3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
