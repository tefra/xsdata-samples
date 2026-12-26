from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.stick_dashed_circle import StickDashedCircle
from musicxml.models.stick_material import StickMaterial
from musicxml.models.stick_parentheses import StickParentheses
from musicxml.models.stick_tip import StickTip
from musicxml.models.stick_type import StickType


@dataclass(kw_only=True)
class Stick:
    class Meta:
        name = "stick"

    tip: StickTip | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dashed_circle: StickDashedCircle | None = field(
        default=None,
        metadata={
            "name": "dashed-circle",
            "type": "Attribute",
        },
    )
    parentheses: StickParentheses | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    stick_type: StickType = field(
        metadata={
            "name": "stick-type",
            "type": "Element",
        }
    )
    stick_material: StickMaterial = field(
        metadata={
            "name": "stick-material",
            "type": "Element",
        }
    )
