from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtLock2:
    class Meta:
        name = "CT_Lock"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    position: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    selection: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    grouping: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ungrouping: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rotation: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cropping: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    verticies: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    adjusthandles: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    text: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    aspectratio: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    shapetype: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
