from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_true_false import StTrueFalse
from ooxml.models.st_true_false_blank import StTrueFalseBlank

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtH:
    class Meta:
        name = "CT_H"

    position: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    polar: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    map: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    invx: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    invy: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    switch: StTrueFalseBlank | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    xrange: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    yrange: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    radiusrange: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
