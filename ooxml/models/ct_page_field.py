from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPageField:
    class Meta:
        name = "CT_PageField"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    fld: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    item: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    hier: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cap: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
