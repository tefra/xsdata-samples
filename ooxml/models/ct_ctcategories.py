from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctcategory import CtCtcategory

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtCtcategories:
    class Meta:
        name = "CT_CTCategories"

    cat: list[CtCtcategory] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
