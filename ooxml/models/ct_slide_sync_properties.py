from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.ct_extension_list_2 import CtExtensionList2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideSyncProperties:
    class Meta:
        name = "CT_SlideSyncProperties"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    server_sld_id: str = field(
        metadata={
            "name": "serverSldId",
            "type": "Attribute",
        }
    )
    server_sld_modified_time: XmlDateTime = field(
        metadata={
            "name": "serverSldModifiedTime",
            "type": "Attribute",
        }
    )
    client_inserted_time: XmlDateTime = field(
        metadata={
            "name": "clientInsertedTime",
            "type": "Attribute",
        }
    )
