from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_property import CtCustomProperty

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomProperties:
    class Meta:
        name = "CT_CustomProperties"

    custom_pr: list[CtCustomProperty] = field(
        default_factory=list,
        metadata={
            "name": "customPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
