from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_gradient_stop_1 import CtGradientStop1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGradientStopList:
    class Meta:
        name = "CT_GradientStopList"

    gs: list[CtGradientStop1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
            "min_occurs": 2,
        },
    )
