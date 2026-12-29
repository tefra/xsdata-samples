from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_xml_cell_pr import CtXmlCellPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSingleXmlCell:
    class Meta:
        name = "CT_SingleXmlCell"

    xml_cell_pr: CtXmlCellPr = field(
        metadata={
            "name": "xmlCellPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    r: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    connection_id: int = field(
        metadata={
            "name": "connectionId",
            "type": "Attribute",
        }
    )
