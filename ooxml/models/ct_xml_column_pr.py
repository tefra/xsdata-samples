from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtXmlColumnPr:
    class Meta:
        name = "CT_XmlColumnPr"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    map_id: int = field(
        metadata={
            "name": "mapId",
            "type": "Attribute",
        }
    )
    xpath: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    denormalized: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    xml_data_type: str = field(
        metadata={
            "name": "xmlDataType",
            "type": "Attribute",
        }
    )
