from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_future_metadata_block import CtFutureMetadataBlock

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFutureMetadata:
    class Meta:
        name = "CT_FutureMetadata"

    bk: list[CtFutureMetadataBlock] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
