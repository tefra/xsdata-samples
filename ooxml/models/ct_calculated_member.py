from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCalculatedMember:
    class Meta:
        name = "CT_CalculatedMember"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    mdx: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    member_name: str | None = field(
        default=None,
        metadata={
            "name": "memberName",
            "type": "Attribute",
        },
    )
    hierarchy: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    parent: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    solve_order: int = field(
        default=0,
        metadata={
            "name": "solveOrder",
            "type": "Attribute",
        },
    )
    set: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
