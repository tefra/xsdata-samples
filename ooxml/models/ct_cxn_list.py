from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cxn import CtCxn

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtCxnList:
    class Meta:
        name = "CT_CxnList"

    cxn: list[CtCxn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
