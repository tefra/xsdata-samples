from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtTextPath:
    class Meta:
        name = "CT_TextPath"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    style: str | None = field(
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
    fitshape: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fitpath: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    trim: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    xscale: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    string: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
