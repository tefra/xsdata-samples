from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_metadata_string_index import CtMetadataStringIndex
from ooxml.models.st_mdx_set_order import StMdxSetOrder

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMdxSet:
    class Meta:
        name = "CT_MdxSet"

    n: list[CtMetadataStringIndex] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ns: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    c: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    o: StMdxSetOrder = field(
        default=StMdxSetOrder.U,
        metadata={
            "type": "Attribute",
        },
    )
