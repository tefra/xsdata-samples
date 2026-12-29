from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_connect_type import StConnectType
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtPath:
    class Meta:
        name = "CT_Path"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    v: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    limo: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    textboxrect: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fillok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    strokeok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    shadowok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    arrowok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    gradientshapeok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    textpathok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    insetpenok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    connecttype: StConnectType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    connectlocs: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    connectangles: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    extrusionok: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
