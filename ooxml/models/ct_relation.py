from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtRelation:
    class Meta:
        name = "CT_Relation"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    idsrc: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    iddest: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    idcntr: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
