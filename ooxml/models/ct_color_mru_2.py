from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtColorMru2:
    class Meta:
        name = "CT_ColorMru"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    colors: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
