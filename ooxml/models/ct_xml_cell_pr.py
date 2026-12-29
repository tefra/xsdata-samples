from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_xml_pr import CtXmlPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtXmlCellPr:
    class Meta:
        name = "CT_XmlCellPr"

    xml_pr: CtXmlPr = field(
        metadata={
            "name": "xmlPr",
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
    unique_name: str | None = field(
        default=None,
        metadata={
            "name": "uniqueName",
            "type": "Attribute",
        },
    )
