from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_bevel_preset_type import StBevelPresetType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtBevel:
    class Meta:
        name = "CT_Bevel"

    w: int = field(
        default=76200,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    h: int = field(
        default=76200,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    prst: StBevelPresetType = field(
        default=StBevelPresetType.CIRCLE,
        metadata={
            "type": "Attribute",
        },
    )
