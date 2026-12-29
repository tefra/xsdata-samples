from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_future_metadata import CtFutureMetadata
from ooxml.models.ct_mdx_metadata import CtMdxMetadata
from ooxml.models.ct_metadata_blocks import CtMetadataBlocks
from ooxml.models.ct_metadata_strings import CtMetadataStrings
from ooxml.models.ct_metadata_types import CtMetadataTypes

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMetadata:
    class Meta:
        name = "CT_Metadata"

    metadata_types: CtMetadataTypes | None = field(
        default=None,
        metadata={
            "name": "metadataTypes",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    metadata_strings: CtMetadataStrings | None = field(
        default=None,
        metadata={
            "name": "metadataStrings",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    mdx_metadata: CtMdxMetadata | None = field(
        default=None,
        metadata={
            "name": "mdxMetadata",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    future_metadata: list[CtFutureMetadata] = field(
        default_factory=list,
        metadata={
            "name": "futureMetadata",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    cell_metadata: CtMetadataBlocks | None = field(
        default=None,
        metadata={
            "name": "cellMetadata",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    value_metadata: CtMetadataBlocks | None = field(
        default=None,
        metadata={
            "name": "valueMetadata",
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
