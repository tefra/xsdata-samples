from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_category import CtCategory

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtCategories:
    class Meta:
        name = "CT_Categories"

    cat: list[CtCategory] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
