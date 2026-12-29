from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_true_false_blank import StTrueFalseBlank

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtProxy:
    class Meta:
        name = "CT_Proxy"

    start: StTrueFalseBlank = field(
        default=StTrueFalseBlank.FALSE,
        metadata={
            "type": "Attribute",
        },
    )
    end: StTrueFalseBlank = field(
        default=StTrueFalseBlank.FALSE,
        metadata={
            "type": "Attribute",
        },
    )
    idref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    connectloc: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
