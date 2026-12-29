from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtColorMenu:
    class Meta:
        name = "CT_ColorMenu"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    strokecolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fillcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    shadowcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    extrusioncolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
