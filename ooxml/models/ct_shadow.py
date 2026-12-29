from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_shadow_type import StShadowType
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtShadow:
    class Meta:
        name = "CT_Shadow"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    on: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: StShadowType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    obscured: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    opacity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    offset: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    offset2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    origin: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    matrix: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
