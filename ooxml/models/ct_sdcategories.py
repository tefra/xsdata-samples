from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_sdcategory import CtSdcategory

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtSdcategories:
    class Meta:
        name = "CT_SDCategories"

    cat: list[CtSdcategory] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
