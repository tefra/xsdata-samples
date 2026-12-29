from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_relation import CtRelation
from ooxml.models.st_ext import StExt

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtRelationTable:
    class Meta:
        name = "CT_RelationTable"

    rel: list[CtRelation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
