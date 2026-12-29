from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_metadata_block import CtMetadataBlock

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMetadataBlocks:
    class Meta:
        name = "CT_MetadataBlocks"

    bk: list[CtMetadataBlock] = field(
        default_factory=list,
        metadata={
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
