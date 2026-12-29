from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_gradient_stop_2 import CtGradientStop2
from ooxml.models.st_gradient_type import StGradientType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtGradientFill:
    class Meta:
        name = "CT_GradientFill"

    stop: list[CtGradientStop2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    type_value: StGradientType = field(
        default=StGradientType.LINEAR,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    degree: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
    left: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
    right: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
    top: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
    bottom: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
