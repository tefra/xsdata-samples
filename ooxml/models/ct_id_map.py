from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtIdMap:
    class Meta:
        name = "CT_IdMap"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    data: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
