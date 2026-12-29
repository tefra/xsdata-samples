from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_line_properties import CtLineProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtLineStyleList:
    class Meta:
        name = "CT_LineStyleList"

    ln: list[CtLineProperties] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
            "min_occurs": 3,
        },
    )
