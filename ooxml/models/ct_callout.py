from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_angle import StAngle
from ooxml.models.st_ext import StExt
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtCallout:
    class Meta:
        name = "CT_Callout"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    on: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    gap: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    angle: StAngle | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dropauto: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    drop: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    distance: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lengthspecified: StTrueFalse = field(
        default=StTrueFalse.F,
        metadata={
            "type": "Attribute",
        },
    )
    length: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    accentbar: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    textborder: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    minusx: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    minusy: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
