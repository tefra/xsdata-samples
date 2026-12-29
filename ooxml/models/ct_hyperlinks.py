from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_hyperlink_3 import CtHyperlink3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtHyperlinks:
    class Meta:
        name = "CT_Hyperlinks"

    hyperlink: list[CtHyperlink3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
