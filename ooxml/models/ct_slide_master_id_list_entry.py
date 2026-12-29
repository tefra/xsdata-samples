from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideMasterIdListEntry:
    class Meta:
        name = "CT_SlideMasterIdListEntry"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    id: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 2147483648,
        },
    )
    schemas_openxmlformats_org_office_document_2006_relationships_id: str = field(
        metadata={
            "name": "id",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
