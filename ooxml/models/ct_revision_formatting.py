from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dxf import CtDxf
from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionFormatting:
    class Meta:
        name = "CT_RevisionFormatting"

    dxf: CtDxf | None = field(
        default=None,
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
    sheet_id: int = field(
        metadata={
            "name": "sheetId",
            "type": "Attribute",
        }
    )
    xf_dxf: bool = field(
        default=False,
        metadata={
            "name": "xfDxf",
            "type": "Attribute",
        },
    )
    s: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    sqref: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
            "required": True,
        },
    )
    start: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    length: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
