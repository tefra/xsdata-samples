from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_metadata_type import CtMetadataType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMetadataTypes:
    class Meta:
        name = "CT_MetadataTypes"

    metadata_type: list[CtMetadataType] = field(
        default_factory=list,
        metadata={
            "name": "metadataType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
