from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_metadata_record import CtMetadataRecord

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMetadataBlock:
    class Meta:
        name = "CT_MetadataBlock"

    rc: list[CtMetadataRecord] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
