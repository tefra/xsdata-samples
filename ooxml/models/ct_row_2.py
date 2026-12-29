from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell import CtCell
from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRow2:
    class Meta:
        name = "CT_Row"

    c: list[CtCell] = field(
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
    r: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    spans: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    s: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    custom_format: bool = field(
        default=False,
        metadata={
            "name": "customFormat",
            "type": "Attribute",
        },
    )
    ht: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    hidden: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    custom_height: bool = field(
        default=False,
        metadata={
            "name": "customHeight",
            "type": "Attribute",
        },
    )
    outline_level: int = field(
        default=0,
        metadata={
            "name": "outlineLevel",
            "type": "Attribute",
        },
    )
    collapsed: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    thick_top: bool = field(
        default=False,
        metadata={
            "name": "thickTop",
            "type": "Attribute",
        },
    )
    thick_bot: bool = field(
        default=False,
        metadata={
            "name": "thickBot",
            "type": "Attribute",
        },
    )
    ph: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
