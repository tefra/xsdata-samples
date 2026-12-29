from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtCustSplit:
    class Meta:
        name = "CT_CustSplit"

    second_pie_pt: list[CtUnsignedInt] = field(
        default_factory=list,
        metadata={
            "name": "secondPiePt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
